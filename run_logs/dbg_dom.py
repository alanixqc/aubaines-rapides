from playwright.sync_api import sync_playwright
URL="https://www.superc.ca/en/aisles/meat-poultry/beef-veal"
with sync_playwright() as p:
    b=p.chromium.launch(headless=True)
    ctx=b.new_context(locale="en-CA", user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36", viewport={"width":1440,"height":900})
    pg=ctx.new_page()
    pg.goto(URL, wait_until="domcontentloaded", timeout=60000)
    try:
        pg.wait_for_selector("#onetrust-accept-btn-handler", timeout=15000); pg.click("#onetrust-accept-btn-handler"); 
    except Exception: pass
    pg.wait_for_timeout(6000)
    print("MAIN TEXT:")
    print(pg.evaluate("document.querySelector('main')?.innerText?.slice(0,800) || 'NO MAIN'"))
    print("=== classes containing product ===")
    print(pg.evaluate("""() => Array.from(document.querySelectorAll('[class*=product]')).map(e=>e.tagName+'.'+String(e.className).slice(0,60)).slice(0,25)"""))
    print("=== api-ish script vars ===")
    print(pg.evaluate("""() => { const s=[]; document.querySelectorAll('script:not([src])').forEach(x=>{ const t=x.textContent||''; if(/product|aisle|api/i.test(t)) s.push(t.slice(0,300)); }); return s.slice(0,3); }"""))
    b.close()
