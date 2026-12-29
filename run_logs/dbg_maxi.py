from playwright.sync_api import sync_playwright
import json,re
URL="https://www.maxi.ca/fr/alimentation/viande/c/27998"
with sync_playwright() as p:
    b=p.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
    ctx=b.new_context(locale="fr-CA", user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36", viewport={"width":1440,"height":900})
    pg=ctx.new_page()
    r=pg.goto(URL, wait_until="domcontentloaded", timeout=60000)
    print("STATUS", r.status if r else None, "TITLE", pg.title())
    pg.wait_for_timeout(5000)
    html=pg.content()
    print("len", len(html), "NEXT_DATA:", '__NEXT_DATA__' in html)
    print("has Access Denied:", "Access Denied" in html)
    print("body head:", pg.evaluate("document.body.innerText.slice(0,200)").replace("\n"," | "))
    b.close()
