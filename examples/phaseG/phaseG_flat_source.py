#!/usr/bin/env python3
"""Refresh the tracked flat-source ZIP from the regenerated manuscript.

This is a packaging helper, not a mathematical verification script.  It keeps
exactly the three members required by submission/build_manuscript.sh and
reproduce_all.py, and verifies every member by readback.
"""
from __future__ import annotations

import hashlib
import os
from pathlib import Path
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parent.parent.parent
OUTPUT = ROOT / "submission/latex_source_flat.zip"
MEMBERS = {
    "main_research_paper.tex": ROOT / "main_research_paper.tex",
    "elsarticle.cls": ROOT / "source_paper/elsarticle.cls",
    "elsarticle-num.bst": ROOT / "source_paper/elsarticle-num.bst",
}


def main() -> int:
    sources = {name: path.read_bytes() for name, path in MEMBERS.items()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=".phaseG-flat.", suffix=".zip", dir=OUTPUT.parent)
    os.close(fd)
    try:
        with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as stream:
            for name in sorted(sources):
                info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                stream.writestr(info, sources[name])
        with zipfile.ZipFile(temporary) as stream:
            if stream.testzip() is not None:
                raise RuntimeError("flat-source ZIP CRC failure")
            if set(stream.namelist()) != set(sources) or len(stream.namelist()) != 3:
                raise RuntimeError("flat-source ZIP member mismatch")
            for name, data in sources.items():
                if stream.read(name) != data:
                    raise RuntimeError("flat-source ZIP readback mismatch: " + name)
        os.replace(temporary, OUTPUT)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)
    data = OUTPUT.read_bytes()
    print("FLAT_SOURCE_MEMBERS=" + ",".join(sorted(sources)))
    print("FLAT_SOURCE_TEX_BYTE_IDENTITY=PASS")
    print("FLAT_SOURCE_TEX_SHA256=" + hashlib.sha256(sources["main_research_paper.tex"]).hexdigest())
    print("FLAT_SOURCE_ZIP_SHA256=" + hashlib.sha256(data).hexdigest())
    print("FLAT_SOURCE_ZIP_BYTES=" + str(len(data)))
    print("FLAT_SOURCE_READBACK=PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
