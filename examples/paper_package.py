#!/usr/bin/env python3
"""Create a comprehensive paper ZIP without substituting a reference PDF.

The input PDF must be the exact Phase 18 artifact: its SHA-256 and page count
are mandatory.  Repository payload comes only from ``git ls-files`` on the
current branch.  The output must be outside the repository so generated ZIP
bytes are never accidentally committed.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import zipfile
from pathlib import Path, PurePosixPath

EXPECTED_EXACT_PDF_SHA256 = "663ce49a31622ec800d72880e0759b48d10a27ea8cdb1887c3e6e0f091b9ee9b"
EXPECTED_EXACT_PDF_PAGES = 30
STALE_ARCHIVE = "Skew-Twist-final-package.zip"
PRESERVED_PDF_DESTINATIONS = {
    "main_research_paper.pdf": "reference/main_research_paper.pdf",
    "submission/main_research_paper.pdf": "reference/submission_main_research_paper.pdf",
}
REQUIRED_PAYLOAD = {
    "main_research_paper.tex",
    "VERIFIED_REFERENCES.bib",
    "verify_all.py",
    "submission/build_manuscript.sh",
    "README.md",
    "submission/AUTHOR_CONFIRMATION_FORM.md",
    "submission/AUTHOR_INPUT_CHECKLIST.md",
}
RESERVED_NAMES = {"PACKAGE_MANIFEST.txt", "PACKAGE_CONTENTS.txt"}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def pdf_page_count(pdf: Path) -> int:
    env = dict(os.environ, LC_ALL="C")
    result = subprocess.run(
        ["pdfinfo", str(pdf)], text=True, capture_output=True, env=env, timeout=120
    )
    if result.returncode:
        raise RuntimeError(f"pdfinfo failed for {pdf}: {result.stderr.strip()}")
    match = re.search(r"^Pages:\s*(\d+)\s*$", result.stdout, re.MULTILINE)
    if not match:
        raise RuntimeError(f"could not determine PDF page count for {pdf}")
    return int(match.group(1))


def tracked_files(repo: Path) -> list[PurePosixPath]:
    result = subprocess.run(
        ["git", "ls-files", "-z"], cwd=repo, capture_output=True, timeout=120
    )
    if result.returncode:
        raise RuntimeError(f"git ls-files failed: {result.stderr.decode(errors='replace')}")
    names = [name.decode() for name in result.stdout.split(b"\0") if name]
    paths = [PurePosixPath(name) for name in names]
    if len(paths) != len(set(paths)):
        raise RuntimeError("git ls-files returned duplicate paths")
    for path in paths:
        if path.is_absolute() or ".." in path.parts:
            raise RuntimeError(f"unsafe repository path: {path}")
    return paths


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("exact_pdf", type=Path)
    parser.add_argument("output_zip", type=Path)
    parser.add_argument("--retrieval-source", required=True)
    args = parser.parse_args()

    repo = args.repo.resolve()
    exact_pdf = args.exact_pdf.resolve()
    output = args.output_zip.resolve()
    if not repo.is_dir():
        raise RuntimeError(f"repository directory is missing: {repo}")
    if not exact_pdf.is_file() or exact_pdf.stat().st_size == 0:
        raise RuntimeError(f"exact PDF is missing or empty: {exact_pdf}")
    if output.exists():
        raise RuntimeError(f"refusing to overwrite existing output: {output}")
    if output == repo or repo in output.parents:
        raise RuntimeError("output ZIP must be outside the repository")

    preserved_paths = {
        (repo / "main_research_paper.pdf").resolve(),
        (repo / "submission/main_research_paper.pdf").resolve(),
    }
    if exact_pdf in preserved_paths:
        raise RuntimeError("a preserved reference PDF is not accepted as the exact artifact")

    actual_pdf_hash = sha256_file(exact_pdf)
    if actual_pdf_hash != EXPECTED_EXACT_PDF_SHA256:
        raise RuntimeError(
            f"exact PDF hash mismatch: expected {EXPECTED_EXACT_PDF_SHA256}, got {actual_pdf_hash}"
        )
    pages = pdf_page_count(exact_pdf)
    if pages != EXPECTED_EXACT_PDF_PAGES:
        raise RuntimeError(f"exact PDF page mismatch: expected 30, got {pages}")

    tracked = tracked_files(repo)
    tracked_names = {path.as_posix() for path in tracked}
    missing_required = sorted(REQUIRED_PAYLOAD - tracked_names)
    if missing_required:
        raise RuntimeError(f"required tracked files are missing: {missing_required}")
    for name in REQUIRED_PAYLOAD:
        if not (repo / name).is_file():
            raise RuntimeError(f"required file is not present: {name}")

    # Each value is a source file.  The exact PDF is added separately below;
    # preserved PDFs are retained only under an explicit reference/ directory.
    payload: dict[str, Path] = {}
    for relative in tracked:
        name = relative.as_posix()
        if name == STALE_ARCHIVE or name.endswith(".log"):
            continue
        if name in RESERVED_NAMES:
            raise RuntimeError(f"reserved package name is already tracked: {name}")
        destination = PRESERVED_PDF_DESTINATIONS.get(name, name)
        if destination in payload:
            raise RuntimeError(f"duplicate archive destination: {destination}")
        source = repo / relative
        if not source.is_file():
            raise RuntimeError(f"tracked file is missing from checkout: {name}")
        payload[destination] = source

    if "main_research_paper.pdf" in payload:
        raise RuntimeError("exact PDF destination collides with a repository payload file")
    payload["main_research_paper.pdf"] = exact_pdf
    missing_payload = sorted(REQUIRED_PAYLOAD - set(payload))
    if missing_payload:
        raise RuntimeError(f"required payload was not packaged: {missing_payload}")

    reference_hashes = {
        destination: sha256_file(repo / source)
        for source, destination in PRESERVED_PDF_DESTINATIONS.items()
    }
    manifest_lines = [
        "Skew-Twist comprehensive paper package",
        "",
        "Exact current manuscript PDF: main_research_paper.pdf",
        f"Exact PDF SHA-256: {actual_pdf_hash}",
        f"Exact PDF pages: {pages}",
        f"Retrieval source: {args.retrieval_source}",
        "The exact PDF was hash-checked on the CI runner; no preserved reference PDF was substituted.",
        "",
        "Preserved reference PDFs (not the exact generated asset):",
    ]
    manifest_lines.extend(
        f"- {destination}: SHA-256 {digest}"
        for destination, digest in sorted(reference_hashes.items())
    )
    manifest_lines.extend(
        [
            "- source_paper/main.pdf is the earlier source paper, not the current manuscript.",
            "",
            "Required current files:",
            "- TeX: main_research_paper.tex",
            "- Bibliography: VERIFIED_REFERENCES.bib",
            "- Programs: all tracked .py, .sh, and .js files are included.",
            "- Documents: tracked Markdown, text, JSON, LaTeX, and other source documents are included.",
            "- submission/latex_source_flat.zip is the separate flat source-only archive.",
            "",
            f"Excluded: {STALE_ARCHIVE} (stale archive) and transient *.log build logs.",
            "Visual review and author confirmations remain pending; this is not a submission-readiness claim.",
            "",
        ]
    )
    manifest = "\n".join(manifest_lines).encode()

    contents_lines = ["name\tbytes\tsha256"]
    for name in sorted(payload):
        source = payload[name]
        contents_lines.append(f"{name}\t{source.stat().st_size}\t{sha256_file(source)}")
    contents_lines.extend(["PACKAGE_MANIFEST.txt\tgenerated", "PACKAGE_CONTENTS.txt\tgenerated"])
    contents = ("\n".join(contents_lines) + "\n").encode()

    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "x", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name in sorted(payload):
            archive.write(payload[name], name)
        archive.writestr("PACKAGE_MANIFEST.txt", manifest)
        archive.writestr("PACKAGE_CONTENTS.txt", contents)

    # Independent read-back checks: do not rely only on the successful write.
    with zipfile.ZipFile(output) as archive:
        if archive.testzip() is not None:
            raise RuntimeError("ZIP CRC verification failed")
        names = archive.namelist()
        if len(names) != len(set(names)):
            raise RuntimeError("duplicate ZIP member names")
        for name in names:
            path = PurePosixPath(name)
            if path.is_absolute() or ".." in path.parts:
                raise RuntimeError(f"unsafe ZIP member: {name}")
        for name in set(payload) | RESERVED_NAMES:
            if name not in names:
                raise RuntimeError(f"ZIP member missing after write: {name}")
        if STALE_ARCHIVE in names:
            raise RuntimeError("stale archive was included")
        if archive.read("main_research_paper.pdf") != exact_pdf.read_bytes():
            raise RuntimeError("exact PDF bytes changed during ZIP creation")
        if archive.read("main_research_paper.tex") != (repo / "main_research_paper.tex").read_bytes():
            raise RuntimeError("TeX bytes changed during ZIP creation")
        if archive.read("VERIFIED_REFERENCES.bib") != (repo / "VERIFIED_REFERENCES.bib").read_bytes():
            raise RuntimeError("bibliography bytes changed during ZIP creation")

    archive_hash = sha256_file(output)
    metadata = {
        "filename": output.name,
        "sha256": archive_hash,
        "bytes": output.stat().st_size,
        "members": len(names),
        "payload_files": len(payload),
        "exact_pdf": {
            "path": "main_research_paper.pdf",
            "sha256": actual_pdf_hash,
            "pages": pages,
            "retrieval_source": args.retrieval_source,
        },
        "reference_pdfs": reference_hashes,
        "excluded": [STALE_ARCHIVE, "transient *.log build logs"],
        "visual_review": "PENDING_HUMAN",
        "author_confirmations": "14/14 PENDING",
    }
    metadata_path = output.parent / "package-metadata.json"
    metadata_path.write_text(json.dumps(metadata, indent=2) + "\n")
    (output.parent / "package-contents.log").write_text(
        "\n".join(sorted(names)) + "\n"
    )
    print(f"PACKAGE_FILENAME={output.name}")
    print(f"PACKAGE_SHA256={archive_hash}")
    print(f"PACKAGE_BYTES={output.stat().st_size}")
    print(f"PACKAGE_MEMBERS={len(names)}")
    print(f"EXACT_PDF_SHA256={actual_pdf_hash}")
    print(f"EXACT_PDF_PAGES={pages}")
    print(f"PACKAGE_METADATA={metadata_path}")
    print("ZIP_READBACK=PASS")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as error:
        print(f"PAPER_PACKAGE_ERROR={error}", file=sys.stderr)
        raise SystemExit(1)
