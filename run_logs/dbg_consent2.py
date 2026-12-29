from playwright.sync_api import sync_playwright
URL="https://www.superc.ca/en/aisles/meat-poultry/beef-veal"
with sync_playwright() as p:
    b=p.chromium.launch(headless=True)
    ctx=b.new_context(locale="en-CA", user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36", viewport={"width":1440,"height":900})
    pg=ctx.new_page()
    pg.goto(URL, wait_until="domcontentloaded", timeout=60000)
    try:
        pg.wait_for_selector("#onetrust-accept-btn-handler", timeout=15000)
        pg.click("#onetrust-accept-btn-handler", timeout=5000)
        print("CLICKED accept")
    except Exception as e:
        print("click err", e)
    pg.wait_for_timeout(3000)
    try:
        pg.wait_for_selector("[data-product-code]", timeout=20000)
    except Exception as e:
        print("no tiles:", str(e)[:120])
    print("count:", pg.evaluate("document.querySelectorAll('[data-product-code]').length"))
    print("banner present:", pg.evaluate("!!document.querySelector('#onetrust-banner-sdk')"))
    print("sample:", pg.evaluate("""() => {const t=document.querySelector('[data-product-code]'); return t?{code:t.getAttribute('data-product-code'), name:t.getAttribute('data-product-name'), txt:(t.innerText||'').slice(0,150)}:null}"""))
    pg.screenshot(path="run_logs/superc_after_consent.png")
    b.close()
