from playwright.sync_api import sync_playwright
URL="https://www.superc.ca/en/aisles/meat-poultry/beef-veal"
reqs=[]
with sync_playwright() as p:
    b=p.chromium.launch(headless=True)
    ctx=b.new_context(locale="en-CA", user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36", viewport={"width":1440,"height":900})
    pg=ctx.new_page()
    pg.on("response", lambda r: reqs.append((r.status, r.request.method, r.url)) if any(k in r.url.lower() for k in ["api","graphql","product","search","aisle"]) else None)
    pg.goto(URL, wait_until="domcontentloaded", timeout=60000)
    pg.wait_for_timeout(12000)
    for i in range(3):
        pg.mouse.wheel(0,1200); pg.wait_for_timeout(2000)
    print("data-product-code:", pg.evaluate("document.querySelectorAll('[data-product-code]').length"))
    print("---REQUESTS---")
    for s,m,u in reqs[-40:]: print(s,m,u[:180])
    pg.screenshot(path="run_logs/superc_dbg2.png")
    b.close()
