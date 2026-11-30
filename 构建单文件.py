# -*- coding: utf-8 -*-
"""把开发版 index.html 的本地图片/字体内联成单文件成品。"""
from pathlib import Path
import base64

root = Path(__file__).resolve().parent
html = (root / "index.html").read_text(encoding="utf-8")

def uri(path: Path, mime: str) -> str:
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")

for img in sorted((root / "assets" / "images").glob("*")):
    if img.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}:
        mime = "image/jpeg" if img.suffix.lower() in {".jpg", ".jpeg"} else f"image/{img.suffix[1:].lower()}"
        html = html.replace(f"assets/images/{img.name}", uri(img, mime))

for font in sorted((root / "assets" / "fonts").glob("*.woff2")):
    html = html.replace(f"assets/fonts/{font.name}", uri(font, "font/woff2"))

out = root / "深时档案.html"
out.write_text(html, encoding="utf-8")
print("built:", out, out.stat().st_size, "bytes")
print("remaining local refs:", html.count("assets/"))
