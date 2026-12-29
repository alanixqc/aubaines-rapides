from playwright.sync_api import sync_playwright
URL="https://www.maxi.ca/fr/alimentation/viande/c/27998"
with sync_playwright() as p:
    b=p.firefox.launch(headless=True)
    ctx=b.new_context(locale="fr-CA", viewport={"width":1440,"height":900},
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:153.0) Gecko/20100101 Firefox/153.0")
    pg=ctx.new_page()
    r=pg.goto(URL, wait_until="load", timeout=90000)
    print("STATUS", r.status if r else None, "| URL", pg.url)
    for i in range(6):
        pg.wait_for_timeout(5000)
        txt=pg.evaluate("document.body?document.body.innerText.length:0")
        print(f"  t+{(i+1)*5}s bodylen={txt} title={pg.title()[:50]!r}")
        if txt>200: break
    html=pg.content()
    print("HTML len", len(html))
    print("HEAD:", html[:600].replace("\n"," "))
    print("BODY:", pg.evaluate("document.body.innerText.slice(0,400)").replace("\n"," | "))
    b.close()
