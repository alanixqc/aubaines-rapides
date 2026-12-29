from playwright.sync_api import sync_playwright
URL="https://www.superc.ca/en/aisles/meat-poultry/beef-veal"
with sync_playwright() as p:
    b=p.firefox.launch(headless=True)
    ctx=b.new_context(locale="en-CA", viewport={"width":1440,"height":900})
    pg=ctx.new_page()
    r=pg.goto(URL, wait_until="load", timeout=90000)
    print("STATUS", r.status if r else None, "| title", pg.title()[:40])
    try:
        pg.wait_for_selector("#onetrust-accept-btn-handler", timeout=15000); pg.click("#onetrust-accept-btn-handler"); print("consent clicked")
    except Exception as e: print("consent:", str(e)[:70])
    pg.wait_for_timeout(8000)
    print("count:", pg.evaluate("document.querySelectorAll('[data-product-code]').length"))
    print("result line:", pg.evaluate("(document.body.innerText.match(/We found [0-9]+ results/)||['none'])[0]"))
    print("cookies:", [c['name'] for c in ctx.cookies() if 'store' in c['name'].lower() or 'STORE' in c['name']])
    print("ls:", pg.evaluate("Object.entries(localStorage).filter(([k])=>/store|pst|psc/i.test(k)).map(([k,v])=>k+'='+String(v).slice(0,60))"))
    b.close()
