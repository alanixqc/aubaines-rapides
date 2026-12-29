from playwright.sync_api import sync_playwright
URL="https://www.superc.ca/en/aisles/meat-poultry/beef-veal"
with sync_playwright() as p:
    b=p.chromium.launch(headless=True)
    ctx=b.new_context(locale="en-CA", user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
    pg=ctx.new_page()
    r=pg.goto(URL, wait_until="domcontentloaded", timeout=60000)
    print("STATUS", r.status if r else None, "URL", pg.url)
    print("TITLE", pg.title())
    pg.wait_for_timeout(5000)
    print("data-product-code:", pg.evaluate("document.querySelectorAll('[data-product-code]').length"))
    print("tiles:", pg.evaluate("document.querySelectorAll('.default-product-tile').length"))
    print("body len:", pg.evaluate("document.body.innerText.length"))
    print("BODY HEAD:", pg.evaluate("document.body.innerText.slice(0,600)").replace("\n"," | "))
    pg.screenshot(path="run_logs/superc_dbg.png")
    b.close()
