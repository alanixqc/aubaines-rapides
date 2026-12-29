from playwright.sync_api import sync_playwright
URL="https://www.maxi.ca/fr/alimentation/viande/c/27998"
with sync_playwright() as p:
    b=p.firefox.launch(headless=True)
    ctx=b.new_context(locale="fr-CA", viewport={"width":1440,"height":900})
    pg=ctx.new_page()
    r=pg.goto(URL, wait_until="domcontentloaded", timeout=60000)
    pg.wait_for_timeout(4000)
    html=pg.content()
    print("STATUS", r.status if r else None)
    print("TITLE", pg.title()[:60])
    print("len", len(html), "| AccessDenied:", "Access Denied" in html, "| NEXT_DATA:", "__NEXT_DATA__" in html)
    print("body:", pg.evaluate("document.body.innerText.slice(0,200)").replace("\n"," | "))
    b.close()
