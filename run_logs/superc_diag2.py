#!/usr/bin/env python3
"""Diag Super C #2 : accepter cookies puis compter les produits."""
import os
from playwright.sync_api import sync_playwright

URLS = [
    "https://www.superc.ca/en/aisles/meat-poultry/beef-veal",
    "https://www.superc.ca/en/aisles/meat-poultry/chicken-turkey",
]
OUT = os.path.join(os.path.dirname(__file__), "superc_diag2")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
    ctx = browser.new_context(locale="fr-CA", viewport={"width": 1440, "height": 1200},
                              user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36")
    page = ctx.new_page()
    page.goto("https://www.superc.ca/en/", wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(3000)
    for sel in ["#onetrust-accept-btn-handler", "button:has-text('Accept All')", "button:has-text('Refuse All')"]:
        try:
            if page.locator(sel).count():
                page.locator(sel).first.click(timeout=5000)
                print("CLICKED:", sel)
                break
        except Exception as e:
            print("miss", sel, e.__class__.__name__)
    page.wait_for_timeout(2000)

    for u in URLS:
        page.goto(u, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(7000)
        # scroll to trigger lazy load
        for _ in range(3):
            page.mouse.wheel(0, 1500)
            page.wait_for_timeout(1500)
        n1 = page.locator("[data-product-name]").count()
        n2 = page.locator(".default-product-tile, .product-tile, [class*='product-tile']").count()
        n_items = page.locator("text=/\\d+ items?/").first.inner_text() if page.locator("text=/\\d+ items?/").count() else "?"
        print(f"{u}\n   data-product-name={n1} tiles={n2} header='{n_items}'")
        page.screenshot(path=f"{OUT}_{u.rstrip('/').split('/')[-1]}.png")
    browser.close()
print("done")
