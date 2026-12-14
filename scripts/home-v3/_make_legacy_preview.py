#!/usr/bin/env python3
"""Copy legacy-home.html to /home-legacy.html for local preview (noindex)."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
src = ROOT / "scripts/home-v3/legacy-home.html"
dst = ROOT / "home-legacy.html"
html = src.read_text(encoding="utf-8")
html = re.sub(r"<title>.*?</title>", "<title>Revo legacy home (preview only)</title>", html, count=1)
if "noindex" not in html[:2500]:
    html = html.replace(
        "<meta charset=\"UTF-8\">",
        "<meta charset=\"UTF-8\">\n  <meta name=\"robots\" content=\"noindex, nofollow\">",
        1,
    )
html = re.sub(r"\s*<link rel=\"canonical\"[^>]*>\s*", "\n", html, count=1)
badge = (
    '<div style="position:fixed;z-index:99999;left:12px;bottom:12px;padding:8px 12px;'
    "border-radius:999px;background:#040a1a;color:#fff;font:600 12px/1.2 Inter,system-ui,sans-serif;"
    'box-shadow:0 8px 24px rgba(0,0,0,.25)">Legacy home preview · not live</div>\n'
)
html = html.replace("<body>", "<body>\n" + badge, 1)
dst.write_text(html, encoding="utf-8")
print(f"wrote {dst} ({dst.stat().st_size} bytes)")
