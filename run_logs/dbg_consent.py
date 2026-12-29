from playwright.sync_api import sync_playwright
URL="https://www.superc.ca/en/aisles/meat-poultry/beef-veal"
with sync_playwright() as p:
    b=p.chromium.launch(headless=True)
    ctx=b.new_context(locale="en-CA", user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36", viewport={"width":1440,"height":900})
    pg=ctx.new_page()
    pg.goto(URL, wait_until="domcontentloaded", timeout=60000)
    pg.wait_for_timeout(4000)
    print("FRAMES:", [f.url[:100] for f in pg.frames])
    info = pg.evaluate("""() => {
      const out=[];
      document.querySelectorAll('button, a[role=button], [class*=button]').forEach(el=>{
        const t=(el.innerText||'').trim().replace(/\s+/g,' ');
        if(t && /accept|refus|accepter|cookie|customize/i.test(t)) out.push({tag:el.tagName, cls:el.className, id:el.id, text:t.slice(0,60)});
      });
      return out;
    }""")
    for i in info: print(i)
    print("--- dialogs ---")
    print(pg.evaluate("""() => Array.from(document.querySelectorAll('[role=dialog], .modal, [class*=consent], [id*=consent], [class*=cookie], [id*=cookie]')).map(e=>({tag:e.tagName,id:e.id,cls:String(e.className).slice(0,80)})).slice(0,15)"""))
    b.close()
