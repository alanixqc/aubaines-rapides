from playwright.sync_api import sync_playwright
import sys, os
sys.path.insert(0,"scrapers")
from scraper_maxi import extract_products, normalize, STORES
URL="https://www.maxi.ca/fr/alimentation/viande/c/27998"
with sync_playwright() as p:
    b=p.firefox.launch(headless=True)
    ctx=b.new_context(locale="fr-CA", viewport={"width":1440,"height":900})
    pg=ctx.new_page()
    pg.goto(URL, wait_until="load", timeout=90000)
    pg.wait_for_timeout(8000)
    html=pg.content()
    open("run_logs/maxi_ff.html","w",encoding="utf-8").write(html)
    b.close()
print("html", len(html), "| NEXT_DATA:", "__NEXT_DATA__" in html)
prods=extract_products(html)
print("PRODUCTS:", len(prods))
if prods:
    n=normalize(prods[0], STORES["maxi"])
    print("SAMPLE:", {k:n[k] for k in ("name","brand","price","was_price","sizing","url")})
