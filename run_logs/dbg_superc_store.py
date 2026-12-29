from playwright.sync_api import sync_playwright
URL="https://www.superc.ca/en/aisles/meat-poultry/beef-veal"
with sync_playwright() as p:
    b=p.firefox.launch(headless=True)
    ctx=b.new_context(locale="fr-CA", viewport={"width":1440,"height":900})
    pg=ctx.new_page()
    pg.goto(URL, wait_until="load", timeout=90000)
    try:
        pg.wait_for_selector("#onetrust-accept-btn-handler", timeout=15000); pg.click("#onetrust-accept-btn-handler")
    except Exception: pass
    pg.wait_for_timeout(3000)
    # find change-store control
    els=pg.evaluate("""() => Array.from(document.querySelectorAll('a,button')).filter(e=>/change store|changer de magasin|magasin/i.test(e.innerText||'')).map(e=>e.tagName+'|'+(e.innerText||'').trim().slice(0,40)+'|'+(e.href||''))""")
    print("CTRLS:", els[:8])
    try:
        pg.click("text=Change store", timeout=6000)
        pg.wait_for_timeout(4000)
        print("modal title:", pg.evaluate("(document.body.innerText.match(/[A-Za-z ]{0,30}store[A-Za-z ]{0,30}/gi)||[]).slice(0,5)"))
        print("inputs:", pg.evaluate("Array.from(document.querySelectorAll('input')).map(i=>i.type+':'+i.placeholder).slice(0,6)"))
    except Exception as e:
        print("click err:", str(e)[:100])
    b.close()
