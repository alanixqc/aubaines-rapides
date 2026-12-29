from playwright.sync_api import sync_playwright
BASE="https://www.superc.ca/en"
with sync_playwright() as p:
    b=p.firefox.launch(headless=True)
    ctx=b.new_context(locale="en-CA", viewport={"width":1440,"height":900})
    pg=ctx.new_page()
    pg.goto(BASE, wait_until="load", timeout=90000)
    try:
        pg.wait_for_selector("#onetrust-accept-btn-handler", timeout=15000); pg.click("#onetrust-accept-btn-handler")
    except Exception: pass
    pg.wait_for_timeout(2500)
    pg.click("text=Change store", timeout=8000); pg.wait_for_timeout(3000)
    loc=pg.locator("#postalCode"); loc.click(); loc.type("J7C 0A1", delay=120)
    pg.wait_for_timeout(1500)
    pg.click("#submit", timeout=8000); pg.wait_for_timeout(7000)
    print("=== BODY SNIP ===")
    print(pg.evaluate("document.body.innerText").replace("\n"," | ")[:1200])
    print("=== RADIO/LIST ===")
    print(pg.evaluate("Array.from(document.querySelectorAll('input[type=radio],li,label')).filter(e=>/super c/i.test(e.innerText||e.value||'')).map(e=>e.tagName+':'+(e.value||'')+'|'+(e.innerText||'').trim().slice(0,60)).slice(0,12)"))
    print("=== CONFIRM BTN ===")
    print(pg.evaluate("Array.from(document.querySelectorAll('button')).filter(b=>/confirm/i.test(b.innerText||'')).map(b=>({id:b.id,dis:b.disabled,cls:String(b.className).slice(0,40)}))"))
    b.close()
