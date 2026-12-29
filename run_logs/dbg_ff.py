from playwright.sync_api import sync_playwright
URL="https://www.maxi.ca/fr/alimentation/viande/c/27998"
with sync_playwright() as p:
    for name,launcher in (("firefox",p.firefox),("webkit",p.webkit)):
        try:
            b=launcher.launch(headless=True)
            ctx=b.new_context(locale="fr-CA", viewport={"width":1440,"height":900})
            pg=ctx.new_page()
            r=pg.goto(URL, wait_until="domcontentloaded", timeout=45000)
            pg.wait_for_timeout(3000)
            print(f"{name}: STATUS {r.status if r else None} | title={pg.title()[:40]!r} | len={len(pg.content())}")
            b.close()
        except Exception as e:
            print(f"{name}: ERR {str(e)[:120]}")
