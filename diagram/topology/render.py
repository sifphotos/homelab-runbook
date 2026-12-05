from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1800,"height":1000},device_scale_factor=float(sys.argv[1]) if len(sys.argv)>1 else 1)
    pg.goto("file:///home/claude/topo/topo.html"); pg.wait_for_timeout(800)
    pg.screenshot(path="topo.png",full_page=True); b.close()
