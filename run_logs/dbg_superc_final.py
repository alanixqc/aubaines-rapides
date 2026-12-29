from playwright.sync_api import sync_playwright
BASE="https://www.superc.ca/en"
CAT="https://www.superc.ca/en/aisles/meat-poultry/beef-veal"
with sync_playwright() as p:
    b=p.firefox.launch(headless=True)
    ctx=b.new_context(locale="en-CA", viewport={"width":1440,"height":900})
    pg=ctx.new_page()
    pg.goto(BASE, wait_until="load", timeout=90000)
    try:
        pg.wait_for_selector("#onetrust-accept-btn-handler", timeout=15000); pg.click("#onetrust-accept-btn-handler")
    except Exception: pass
    pg.wait_for_timeout(2500)
    pg.click("text=Change store", timeout=8000); pg.wait_for_timeout(3000)
    loc=pg.locator("#postalCode"); loc.click(); loc.type("J7C 0A1", delay=120)
    pg.wait_for_timeout(1500); pg.click("#submit", timeout=8000); pg.wait_for_timeout(6000)
    pg.click("li:has-text('Super C - Blainville')", timeout=8000); pg.wait_for_timeout(2000)
    print("setMy disabled?", pg.evaluate("Array.from(document.querySelectorAll('button')).filter(b=>/setMyStore/i.test(b.className)).map(b=>b.disabled)"))
    try:
        pg.click("button.setMyStoreButton", timeout=6000)
    except Exception:
        pg.evaluate("Array.from(document.querySelectorAll('button')).filter(b=>/setMyStore/i.test(b.className))[0].click()")
    pg.wait_for_timeout(5000)
    print("store now:", pg.evaluate("document.body.innerText.match(/Super C - [A-Za-zÀ-ÿ' -]{3,30}/)?.[0]"))
    pg.goto(CAT, wait_until="load", timeout=90000); pg.wait_for_timeout(9000)
    print("COUNT:", pg.evaluate("document.querySelectorAll('[data-product-code]').length"))
    print("RESULT:", pg.evaluate("(document.body.innerText.match(/We found [0-9]+ results/)||['none'])[0]"))
    print("cookies:", [c['name'] for c in ctx.cookies() if 'store' in c['name'].lower()])
    b.close()
