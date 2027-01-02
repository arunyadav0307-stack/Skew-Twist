#!/usr/bin/env python3
"""Render an exact PDF and record automated, non-visual audit evidence.

The script never treats automated metrics as a visual inspection. It requires
Poppler and Pillow, verifies the supplied expected hash and page count, and
writes a PDF copy, rendered pages, logs, CSV metrics, JSON, and Markdown into a
new output directory. No repository reference PDF is read or substituted.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image


def capture(command: list[str], log: Path, check: bool = True) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(command, text=True, capture_output=True, timeout=300)
    log.write_text(result.stdout + (("\n" + result.stderr) if result.stderr else ""))
    if check and result.returncode:
        raise RuntimeError(f"command failed ({result.returncode}): {' '.join(command)}; see {log}")
    return result


def logged(command: list[str], log: Path) -> None:
    with log.open("w") as stream:
        result = subprocess.run(command, stdout=stream, stderr=subprocess.STDOUT, timeout=300)
    if result.returncode:
        raise RuntimeError(f"command failed ({result.returncode}): {' '.join(command)}; see {log}")


def field(text: str, name: str) -> str:
    match = re.search(rf"^{re.escape(name)}:\s*(.+)$", text, re.MULTILINE)
    if not match:
        raise RuntimeError(f"missing pdfinfo field: {name}")
    return match.group(1).strip()


def image_metrics(path: Path) -> dict[str, object]:
    with Image.open(path) as image:
        gray = image.convert("L")
        width, height = gray.size
        # Pixels below 250 are treated as non-white for a conservative layout
        # heuristic. This is not a determination of clipping or visual quality.
        mask = gray.point(lambda value: 255 if value < 250 else 0)
        nonwhite = mask.histogram()[255]
        bbox = mask.getbbox()
        edge = False
        if bbox is not None:
            edge = (
                bbox[0] <= 2
                or bbox[1] <= 2
                or bbox[2] >= width - 2
                or bbox[3] >= height - 2
            )
        return {
            "width": width,
            "height": height,
            "nonwhite_fraction": nonwhite / (width * height),
            "edge_candidate": edge,
            "bbox": list(bbox) if bbox is not None else None,
        }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--expected-sha256", required=True)
    parser.add_argument("--expected-pages", type=int, required=True)
    args = parser.parse_args()

    pdf = args.pdf.resolve()
    if not pdf.is_file() or pdf.stat().st_size == 0:
        raise RuntimeError(f"PDF is missing or empty: {pdf}")
    expected_hash = args.expected_sha256.lower()
    actual_hash = hashlib.sha256(pdf.read_bytes()).hexdigest()
    if actual_hash != expected_hash:
        raise RuntimeError(f"PDF hash mismatch: expected {expected_hash}, got {actual_hash}")

    out = args.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=False)
    pages_dir = out / "pages"
    pages_dir.mkdir()
    shutil.copy2(pdf, out / "main_research_paper.pdf")

    info_result = capture(["pdfinfo", str(pdf)], out / "pdfinfo.txt")
    info = info_result.stdout
    page_count = int(field(info, "Pages"))
    if page_count != args.expected_pages:
        raise RuntimeError(f"page count mismatch: expected {args.expected_pages}, got {page_count}")
    page_size = field(info, "Page size")
    file_size = field(info, "File size")

    capture(["pdffonts", str(pdf)], out / "pdffonts.txt")
    font_text = (out / "pdffonts.txt").read_text(errors="replace")
    font_flags: list[str] = []
    for line in font_text.splitlines():
        lower = line.lower()
        if "notdef" in lower:
            font_flags.append(f"NOTDEF_FONT_LINE: {line.strip()}")
        parts = line.split()
        if len(parts) >= 8 and parts[-5] == "no":
            font_flags.append(f"FONT_NOT_EMBEDDED_REVIEW: {line.strip()}")

    url_result = capture(["pdfinfo", "-url", str(pdf)], out / "urls.txt", check=False)
    url_text = url_result.stdout + url_result.stderr
    urls = re.findall(r"https?://\S+", url_text)

    logged(
        ["pdftotext", "-layout", str(pdf), str(out / "main_research_paper.txt")],
        out / "pdftotext.log",
    )
    text = (out / "main_research_paper.txt").read_text(errors="replace")
    text_pages = text.split("\f")
    if text_pages and not text_pages[-1].strip():
        text_pages = text_pages[:-1]

    logged(
        ["pdftoppm", "-png", "-r", "144", str(pdf), str(pages_dir / "page")],
        out / "render.log",
    )
    images = sorted(
        pages_dir.glob("page-*.png"),
        key=lambda path: int(re.search(r"page-(\d+)\.png$", path.name).group(1)),
    )
    if len(images) != page_count:
        raise RuntimeError(f"render count mismatch: pdfinfo={page_count}, images={len(images)}")

    rows: list[dict[str, object]] = []
    for index, image_path in enumerate(images, start=1):
        metrics = image_metrics(image_path)
        page_text = text_pages[index - 1] if index <= len(text_pages) else ""
        flags: list[str] = []
        if not page_text.strip():
            flags.append("NO_EXTRACTABLE_TEXT")
        if "\ufffd" in page_text or "??" in page_text:
            flags.append("TEXT_MARKER_REVIEW")
        if metrics["nonwhite_fraction"] < 0.0001 and len(page_text.strip()) < 20:
            flags.append("BLANK_CANDIDATE")
        if metrics["edge_candidate"]:
            flags.append("EDGE_CONTENT_CANDIDATE")
        rows.append(
            {
                "page": index,
                "rendered_file": str(image_path.relative_to(out)),
                "width": metrics["width"],
                "height": metrics["height"],
                "nonwhite_fraction": f'{metrics["nonwhite_fraction"]:.8f}',
                "edge_candidate": str(metrics["edge_candidate"]).lower(),
                "text_characters": len(page_text.strip()),
                "text_words": len(page_text.split()),
                "automated_flags": ";".join(flags) if flags else "none",
                "visual_review": "PENDING_HUMAN",
            }
        )

    with (out / "page_metrics.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    global_flags: list[str] = []
    if len(text_pages) != page_count:
        global_flags.append(f"TEXT_PAGE_COUNT_MISMATCH:{len(text_pages)}!={page_count}")
    global_flags.extend(font_flags)
    if url_result.returncode:
        global_flags.append("URL_EXTRACTION_UNAVAILABLE")
    flagged_pages = [row for row in rows if row["automated_flags"] != "none"]
    if flagged_pages:
        global_flags.append(f"AUTOMATED_PAGE_FLAG_COUNT:{len(flagged_pages)}")

    metadata = {
        "pdf": {
            "sha256": actual_hash,
            "expected_sha256": expected_hash,
            "bytes": pdf.stat().st_size,
        },
        "pdfinfo": {"pages": page_count, "page_size": page_size, "file_size": file_size},
        "render": {
            "dpi": 144,
            "rendered_pages": len(images),
            "visual_inspection": "NOT_PERFORMED",
        },
        "text": {
            "extracted_page_count": len(text_pages),
            "replacement_or_question_mark_pages": [
                row["page"] for row in rows if "TEXT_MARKER_REVIEW" in row["automated_flags"]
            ],
        },
        "fonts": {"report": "pdffonts.txt", "flags": font_flags},
        "urls": {
            "status": "captured" if not url_result.returncode else "unavailable",
            "count": len(urls),
            "report": "urls.txt",
        },
        "pages": rows,
        "automated_flagged_pages": len(flagged_pages),
        "global_flags": global_flags,
        "visual_review": "NOT_PERFORMED — automated metrics are not visual inspection",
        "manual_review_required": [
            "text clipping and overflow",
            "missing glyphs or font substitutions",
            "mathematical symbols and equation alignment/numbering",
            "tables and figures/captions",
            "heading hierarchy and spacing",
            "page breaks and blank pages",
            "bibliography formatting and references/hyperlinks",
            "headers, footers, page numbers, and final-page layout",
        ],
    }
    (out / "automated_audit.json").write_text(json.dumps(metadata, indent=2) + "\n")

    lines = [
        "# Automated PDF audit — not a visual inspection",
        "",
        f"SHA-256: `{actual_hash}`",
        f"Pages: {page_count}; rendered pages: {len(images)}; rendered at 144 DPI.",
        "Arena visual inspection: **NOT PERFORMED**. Automated flags require human review.",
        "",
        "| Page | Image | Dimensions | Non-white fraction | Text chars | Automated flags | Visual review |",
        "|---:|---|---:|---:|---:|---|---|",
    ]
    for row in rows:
        lines.append(
            f"| {row['page']} | {row['rendered_file']} | {row['width']}x{row['height']} | "
            f"{row['nonwhite_fraction']} | {row['text_characters']} | {row['automated_flags']} | PENDING_HUMAN |"
        )
    lines.extend(["", "## Global automated flags", ""])
    lines.extend(f"- {flag}" for flag in global_flags)
    if not global_flags:
        lines.append("- None detected by the automated checks; this is not a visual pass.")
    (out / "AUTOMATED_AUDIT.md").write_text("\n".join(lines) + "\n")

    print(f"EXACT_PDF_SHA256={actual_hash}")
    print(f"TOTAL_PAGES={page_count}")
    print(f"RENDERED_PAGES={len(images)}")
    print(f"AUTOMATED_FLAGGED_PAGES={len(flagged_pages)}")
    print("VISUAL_INSPECTION=NOT_PERFORMED")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as error:
        print(f"PDF_AUDIT_ERROR={error}", file=sys.stderr)
        raise SystemExit(1)
