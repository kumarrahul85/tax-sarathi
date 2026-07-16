"""Peek at a live Chrome tab over CDP (read-only). Usage:
    python pw_peek.py            -> auto-pick incometax.gov.in tab, else last tab
    python pw_peek.py <keyword>  -> pick tab whose URL/title contains keyword
Saves screenshot to pw_peek.png and prints page title, URL, and visible text.

Requires: pip install playwright  (no browser download needed — attaches to
your own Chrome, which must be launched with --remote-debugging-port=9222).
"""
import sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from playwright.sync_api import sync_playwright

KEYWORD = sys.argv[1].lower() if len(sys.argv) > 1 else "incometax"

with sync_playwright() as p:
    browser = p.chromium.connect_over_cdp("http://localhost:9222")
    pages = [pg for ctx in browser.contexts for pg in ctx.pages]
    if not pages:
        sys.exit("No open tabs found.")
    page = next((pg for pg in pages
                 if KEYWORD in pg.url.lower() or KEYWORD in (pg.title() or "").lower()),
                pages[-1])
    page.bring_to_front()
    print("TITLE:", page.title())
    print("URL:", page.url)
    page.screenshot(path="pw_peek.png", full_page=True)
    print("Screenshot saved: pw_peek.png")
    print("-" * 80)
    text = page.evaluate("document.body.innerText")
    print(text[:15000])
