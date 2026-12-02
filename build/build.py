"""Builds the self-contained index.html: inlines fonts, logo, favicon and photo as data URIs.
Usage: python3 build/build.py   (run from the repo root, after editing build/index.template.html)"""
import base64, re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
s = (root / "build" / "index.template.html").read_text()
mime = {".woff2": "font/woff2", ".svg": "image/svg+xml", ".jpg": "image/jpeg"}
inline = ["assets/fonts/*.woff2", "assets/wordmark-reversed.svg", "assets/monogram.svg", "assets/kelly.jpg"]
for pattern in inline:
    for f in sorted(root.glob(pattern)):
        rel = f.relative_to(root).as_posix()
        uri = f"data:{mime[f.suffix]};base64," + base64.b64encode(f.read_bytes()).decode()
        s = s.replace(rel, uri)
(root / "index.html").write_text(s)
print("built index.html", len(s) // 1024, "KB")
