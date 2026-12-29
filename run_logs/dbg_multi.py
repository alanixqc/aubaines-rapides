from playwright.sync_api import sync_playwright
URLS=[
 "https://www.superc.ca/en/aisles/meat-poultry/beef-veal?page=1",
 "https://www.superc.ca/en/aisles/meat-poultry/chicken-turkey",
 "https://www.superc.ca/en/aisles/fruits-vegetables",
 "https://www.superc.ca/en/aisles",
]
with sync_playwright() as p:
    b=p.chromium.launch(headless=True)
    ctx=b.new_context(locale="en-CA", user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36", viewport={"width":1440,"height":900})
    pg=ctx.new_page()
    pg.goto("https://www.superc.ca/en", wait_until="domcontentloaded", timeout=60000)
    try:
        pg.wait_for_selector("#onetrust-accept-btn-handler", timeout=15000); pg.click("#onetrust-accept-btn-handler")
        print("consent ok")
    except Exception as e: print("consent", str(e)[:60])
    for u in URLS:
        try:
            pg.goto(u, wait_until="domcontentloaded", timeout=45000)
            pg.wait_for_timeout(5000)
            cnt=pg.evaluate("document.querySelectorAll('[data-product-code]').length")
            txt=pg.evaluate("(document.body.innerText.match(/We found [0-9]+ results/)||['no-count'])[0]")
            print(f"{cnt:4d} | {txt} | {u}")
        except Exception as e:
            print("ERR", u, str(e)[:80])
    b.close()
