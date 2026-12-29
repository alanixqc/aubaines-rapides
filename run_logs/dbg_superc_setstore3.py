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
    pg.fill("#postalCode", "J7C0A1"); pg.wait_for_timeout(1500)
    print("submit disabled?", pg.evaluate("document.querySelector('#submit').disabled"))
    pg.click("#submit", timeout=8000); pg.wait_for_timeout(6000)
    print("=== STORE LIST ===")
    print(pg.evaluate("(document.querySelector('.modal-store-selector, [role=dialog]')?.innerText || '').slice(0,800)"))
    print("RADIOS:", pg.evaluate("Array.from(document.querySelectorAll('input[name*=store], input[type=radio]')).map(i=>({id:i.id,val:i.value,dis:i.disabled})).slice(0,8)"))
    b.close()
