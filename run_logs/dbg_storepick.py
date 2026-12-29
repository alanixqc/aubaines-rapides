from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(headless=True)
    ctx=b.new_context(locale="en-CA", user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36", viewport={"width":1440,"height":900})
    pg=ctx.new_page()
    pg.goto("https://www.superc.ca/en/aisles/meat-poultry/beef-veal", wait_until="domcontentloaded", timeout=60000)
    try:
        pg.wait_for_selector("#onetrust-accept-btn-handler", timeout=15000); pg.click("#onetrust-accept-btn-handler")
    except Exception: pass
    pg.wait_for_timeout(3000)
    print("CHANGE STORE LINKS:")
    print(pg.evaluate("""() => Array.from(document.querySelectorAll('a')).filter(a=>/change store|store locator|find a store/i.test(a.innerText||'')).map(a=>a.innerText.trim()+' -> '+a.href)"""))
    print("LOCALSTORAGE KEYS:", pg.evaluate("Object.keys(localStorage).slice(0,30)"))
    print("COOKIE NAMES:", [c['name'] for c in ctx.cookies()])
    b.close()
