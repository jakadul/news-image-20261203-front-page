"""Render page.html to a 1024x1024 PNG. Usage: python3 tools/render.py <page.html> <out.png>"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1024, "height": 1024})
    pg.goto(Path(sys.argv[1]).resolve().as_uri())
    pg.screenshot(path=sys.argv[2])
    print("overflow:", pg.evaluate("document.body.scrollHeight"))
    b.close()
