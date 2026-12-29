from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(headless=True)
    ctx=b.new_context(locale="en-CA", user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36", viewport={"width":1440,"height":900})
    pg=ctx.new_page()
    caps=[]
    pg.on("request", lambda r: caps.append((r.method, r.url, r.post_data)) if r.resource_type in ("xhr","fetch") else None)
    pg.goto("https://www.superc.ca/en/aisles/meat-poultry/beef-veal", wait_until="domcontentloaded", timeout=60000)
    try:
        pg.wait_for_selector("#onetrust-accept-btn-handler", timeout=15000); pg.click("#onetrust-accept-btn-handler")
    except Exception: pass
    pg.wait_for_timeout(8000)
    print("COOKIES:", [(c['name'], c['value'][:30]) for c in ctx.cookies()])
    print("=== XHR ===")
    for m,u,d in caps[-25:]: print(m, u[:150], (d or '')[:80])
    b.close()
