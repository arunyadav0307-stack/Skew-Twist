// Node harness for texlive.js pdftex-worker.js (emscripten asm.js build, TeX Live 2016-era pdftex)
// Usage: node harness.js <workdir> <source.tex>
// Persists .aux/.out/.toc/.lof/.lot between runs so cross-references resolve.
const fs = require('fs');
const path = require('path');
const TLJS = path.dirname(__filename);
const WORK = process.argv[2] || path.join(TLJS, 'work');
const SRC = process.argv[3] || 'test.tex';
const BASE = SRC.replace(/\.tex$/, '');
const PERSIST = ['.aux', '.out', '.toc', '.lof', '.lot'];

function diskPath(url) {
  let u = String(url).replace(/^\.\//, '');
  if (u.startsWith('texlive/')) return path.join(TLJS, u);
  if (u === 'texlive.lst') return path.join(TLJS, 'texlive.lst');
  return path.join(WORK, u);
}
global.XMLHttpRequest = class {
  open(method, url, async) { this.method = String(method).toUpperCase(); this.url = url; this.async = async; this.responseType = 'text'; this.status = 0; this.response = null; this.responseText = null; }
  setRequestHeader() {}
  overrideMimeType() {}
  getResponseHeader(name) {
    const n = String(name).toLowerCase();
    if (n === 'content-length') { try { return String(fs.statSync(diskPath(this.url)).size); } catch (e) { return null; } }
    return null;
  }
  send() {
    const p = diskPath(this.url);
    try {
      if (this.method === 'HEAD') { this.status = 200; this.response = ''; }
      else {
        const buf = fs.readFileSync(p);
        this.status = 200;
        if (this.responseType === 'arraybuffer') {
          this.response = buf.buffer.slice(buf.byteOffset, buf.byteOffset + buf.byteLength);
        } else { this.response = buf.toString('latin1'); }
        this.responseText = buf.toString('latin1');
      }
      if (this.onload) this.onload();
    } catch (e) { this.status = 404; this.response = ''; if (this.onerror) this.onerror(e); }
  }
};

global.importScripts = function () {};
const out = [];
global.self = { postMessage: (m) => { try { out.push(JSON.parse(m)); } catch (e) {} }, onmessage: null };
global.window = undefined;

const code = fs.readFileSync(path.join(TLJS, 'pdftex-worker.js'), 'utf8');
(0, eval)(code);
const send = (cmd, args) => { out.length = 0; try { self.onmessage({ data: JSON.stringify({ command: cmd, arguments: args }) }); } catch (e) { return [{ err: e.message }]; } return out.slice(); };

send('set_TOTAL_MEMORY', [402653184]);
const src = fs.readFileSync(path.join(WORK, SRC), 'utf8');
send('FS_createDataFile', ['/', SRC, src, true, true]);
for (const f of fs.readdirSync(WORK)) {
  if (f === SRC) continue;
  const st = fs.statSync(path.join(WORK, f));
  if (st.isFile() && /\.(cls|sty|bst|tex|bbl|fd)$/.test(f)) {
    send('FS_createDataFile', ['/', f, fs.readFileSync(path.join(WORK, f), 'latin1'), true, true]);
  }
}
// restore aux/out/toc from disk (persistence across runs)
for (const ext of PERSIST) {
  const p = path.join(WORK, BASE + ext);
  if (fs.existsSync(p)) {
    send('FS_createDataFile', ['/', BASE + ext, fs.readFileSync(p, 'latin1'), true, true]);
    console.log('[harness] restored', BASE + ext, fs.statSync(p).size, 'bytes');
  }
}
send('FS_createLazyFilesFromList', ['/', 'texlive.lst', './texlive', true, true]);

const msgs = send('run', ['-interaction=nonstopmode', '-output-format', 'pdf', SRC]);
for (const m of msgs) {
  if (m.command === 'stdout' || m.command === 'stderr') process.stdout.write(m.contents + '\n');
  else console.log('[harness:msg]', JSON.stringify(m).slice(0, 200));
}
// save aux/out/log from FS to disk for the next run
for (const ext of ['.aux', '.out', '.toc', '.log']) {
  out.length = 0;
  try { self.onmessage({ data: JSON.stringify({ command: 'FS_readFile', arguments: ['/' + BASE + ext] }) }); } catch (e) {}
  const r = out.find(m => m.command === 'result' && typeof m.result === 'string');
  if (r && r.result.length) {
    fs.writeFileSync(path.join(WORK, BASE + ext), Buffer.from(r.result, 'latin1'));
    console.log('[harness] saved', BASE + ext, r.result.length, 'bytes');
  }
}
out.length = 0;
try { self.onmessage({ data: JSON.stringify({ command: 'FS_readFile', arguments: ['/' + BASE + '.pdf'] }) }); } catch (e) { console.log('[harness] read error:', e.message); }
const r = out.find(m => m.command === 'result' && typeof m.result === 'string' && m.result.length > 100);
if (r) {
  const buf = Buffer.from(r.result, 'latin1');
  fs.writeFileSync(path.join(WORK, BASE + '.pdf'), buf);
  console.log('[harness] PDF written:', buf.length, 'bytes ->', path.join(WORK, BASE + '.pdf'));
} else {
  console.log('[harness] no pdf; last msgs:', JSON.stringify(out).slice(0, 300));
}
