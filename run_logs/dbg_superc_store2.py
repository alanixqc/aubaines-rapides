from playwright.sync_api import sync_playwright
URL="https://www.superc.ca/en/aisles/meat-poultry/beef-veal"
with sync_playwright() as p:
    b=p.firefox.launch(headless=True)
    ctx=b.new_context(locale="en-CA", viewport={"width":1440,"height":900})
    pg=ctx.new_page()
    pg.goto(URL, wait_until="load", timeout=90000)
    try:
        pg.wait_for_selector("#onetrust-accept-btn-handler", timeout=15000); pg.click("#onetrust-accept-btn-handler")
    except Exception: pass
    pg.wait_for_timeout(3000)
    pg.click("text=Change store", timeout=8000)
    pg.wait_for_timeout(4000)
    print("=== MODAL TEXT ===")
    print(pg.evaluate("(document.querySelector('[role=dialog], .modal, .store-selector, [class*=store]')?.innerText || 'none').slice(0,700)"))
    print("=== RADIOS/LABELS ===")
    print(pg.evaluate("""() => Array.from(document.querySelectorAll('input[type=radio], label')).map(e=>e.tagName+':'+(e.value||'')+'|'+(e.innerText||'').trim().slice(0,50)).slice(0,12)"""))
    print("=== SELECT ===")
    print(pg.evaluate("Array.from(document.querySelectorAll('select')).map(s=>s.name+'::'+Array.from(s.options).map(o=>o.text).slice(0,10).join(' / '))"))
    b.close()
