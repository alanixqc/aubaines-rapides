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
    inp=pg.locator("input[type=text]").first
    inp.fill("J7C 0A1")
    print("filled:", inp.input_value())
    pg.click("button:has-text('Find')", timeout=8000)
    pg.wait_for_timeout(5000)
    print("=== RESULTS ===")
    print(pg.evaluate("(document.querySelector('[role=dialog], .modal')?.innerText || document.body.innerText).slice(0,900)"))
    b.close()
