from playwright.sync_api import sync_playwright
URL="https://www.superc.ca/en/aisles/meat-poultry/beef-veal"
with sync_playwright() as p:
    b=p.firefox.launch(headless=True)
    ctx=b.new_context(locale="en-CA", viewport={"width":1440,"height":900})
    pg=ctx.new_page()
    pg.goto(URL, wait_until="load", timeout=90000)
    try:
        pg.wait_for_selector("#onetrust-accept-btn-handler", timeout=15000); pg.click("#onetrust-accept-btn-handler")
    except Exception: pass
    pg.wait_for_timeout(2500)
    pg.click("text=Change store", timeout=8000); pg.wait_for_timeout(3000)
    loc=pg.locator("#postalCode")
    loc.click()
    loc.type("J7C 0A1", delay=120)
    pg.wait_for_timeout(2000)
    print("val:", loc.input_value(), "| disabled:", pg.evaluate("document.querySelector('#submit').disabled"))
    if not pg.evaluate("document.querySelector('#submit').disabled"):
        pg.click("#submit", timeout=8000); pg.wait_for_timeout(6000)
        print("=== LIST ===")
        print(pg.evaluate("(document.querySelector('.modal-store-selector, [role=dialog]')?.innerText||'').slice(0,700)")
)
    else:
        print("still disabled; input attrs:", pg.evaluate("JSON.stringify(Array.from(document.querySelector('#postalCode').attributes).map(a=>a.name+'='+a.value))"))
    b.close()
