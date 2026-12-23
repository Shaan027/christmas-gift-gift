#!/usr/bin/env python3
"""Turn a PDF into one self-contained, offline page-flip HTML file.

Usage:
  python tools/make_flipbook.py book.pdf --title "My Book" --out books/my-book.html
  python tools/make_flipbook.py book.pdf --title "My Book" --out private/my-book.html \
      --front assets/covers/front.png --back assets/covers/back.png
"""
import argparse, base64, io, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent


def cover_uri(path):
    if not path:
        return ""
    data = pathlib.Path(path).read_bytes()
    try:  # shrink to JPEG when Pillow is available
        from PIL import Image
        im = Image.open(io.BytesIO(data)).convert("RGB")
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=88)
        return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
    except ImportError:
        mime = "image/png" if str(path).lower().endswith(".png") else "image/jpeg"
        return f"data:{mime};base64," + base64.b64encode(data).decode()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf")
    ap.add_argument("--title", default=None, help="Title shown at the top of the reader")
    ap.add_argument("--out", required=True, help="Output .html path")
    ap.add_argument("--front", help="Optional front cover image (png/jpg)")
    ap.add_argument("--back", help="Optional back cover image (png/jpg)")
    a = ap.parse_args()

    pdf = pathlib.Path(a.pdf)
    if not pdf.is_file():
        sys.exit(f"PDF not found: {pdf}")
    title = a.title or pdf.stem.replace("_", " ")
    vendor = HERE / "vendor"
    html = (HERE / "template.html").read_text(encoding="utf-8")
    html = (html.replace("__FRONT__", cover_uri(a.front))
                .replace("__BACK__", cover_uri(a.back))
                .replace("__TITLE__", title)
                .replace("__PDFJS__", (vendor / "pdf.min.js").read_text(encoding="utf-8"))
                .replace("__WORKER__", (vendor / "pdf.worker.min.js").read_text(encoding="utf-8"))
                .replace("__FLIP__", (vendor / "page-flip.browser.js").read_text(encoding="utf-8"))
                .replace("__PDF__", base64.b64encode(pdf.read_bytes()).decode()))
    out = pathlib.Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(f"Wrote {out} ({out.stat().st_size/1e6:.1f} MB)")


if __name__ == "__main__":
    main()
