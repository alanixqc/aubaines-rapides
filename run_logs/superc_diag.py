#!/usr/bin/env python3
"""Diag Super C : screenshot + dump HTML de la page categorie (headless)."""
import sys, os
from playwright.sync_api import sync_playwright

URL = "https://www.superc.ca/en/aisles/meat-poultry/beef-veal"
OUT = os.path.join(os.path.dirname(__file__), "run_logs", "superc_diag")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
    ctx = browser.new_context(locale="fr-CA", viewport={"width": 1440, "height": 1200},
                              user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36")
    page = ctx.new_page()
    resp = page.goto(URL, wait_until="domcontentloaded", timeout=60000)
    print("STATUS:", resp.status if resp else None)
    print("TITLE:", page.title())
    page.wait_for_timeout(6000)
    html = page.content()
    print("HTML LEN:", len(html))
    for marker in ["product-tile", "data-product-name", "__NEXT_DATA__", "cf-", "Access Denied", "challenge", "store"]:
        print(f"  {marker}: {html.lower().count(marker.lower())}")
    page.screenshot(path=OUT + ".png", full_page=False)
    with open(OUT + ".html", "w", encoding="utf-8") as f:
        f.write(html)
    print("SAVED:", OUT + ".png")
    browser.close()
