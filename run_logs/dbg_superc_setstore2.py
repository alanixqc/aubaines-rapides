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
    print("FIND BTNS:", pg.evaluate("Array.from(document.querySelectorAll('button.find-btn')).map(b=>({id:b.id, vis:!!(b.offsetWidth||b.offsetHeight), disabled:b.disabled}))"))
    inp=pg.locator("input[type=text]").first
    inp.fill("J7C0A1"); pg.wait_for_timeout(1200)
    print("after fill:", pg.evaluate("Array.from(document.querySelectorAll('button.find-btn')).map(b=>({id:b.id, disabled:b.disabled, vis:!!(b.offsetWidth||b.offsetHeight)}))"))
    pg.locator("button.find-btn").nth(0).click(force=True)
    pg.wait_for_timeout(6000)
    txt=pg.evaluate("(document.querySelector('[role=dialog], .modal')?.innerText || document.body.innerText)")
    print("=== AFTER FIND ===")
    print(txt[:900])
    b.close()
