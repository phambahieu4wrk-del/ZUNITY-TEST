from playwright.sync_api import sync_playwright
import os

HTML_PATH = os.path.abspath(r"c:\Users\hieufam\Downloads\websitetest\index.html")
OUT_DIR   = r"c:\Users\hieufam\Downloads\websitetest\screenshots"
os.makedirs(OUT_DIR, exist_ok=True)

SECTIONS = [
    ("hero",         0),
    ("story",        None),
    ("products",     None),
    ("ingredients",  None),
    ("why",          None),
    ("testimonials", None),
    ("faq",          None),
    ("cta",          None),
]

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    page.goto(f"file:///{HTML_PATH}")
    page.wait_for_timeout(1200)

    # Force all animations to be visible (for screenshot purposes)
    page.evaluate("""
        document.querySelectorAll('[data-anim]').forEach(el => {
            el.classList.add('visible');
        });
    """)
    page.wait_for_timeout(300)

    # Full page screenshot
    page.screenshot(path=os.path.join(OUT_DIR, "full_page.png"), full_page=True)
    print("Full page screenshot saved.")

    # Hero viewport
    page.screenshot(path=os.path.join(OUT_DIR, "hero.png"))
    print("Hero screenshot saved.")

    # Each section
    for name, _ in SECTIONS[1:]:
        try:
            el = page.locator(f"#{name}")
            el.scroll_into_view_if_needed()
            page.wait_for_timeout(600)
            el.screenshot(path=os.path.join(OUT_DIR, f"{name}.png"))
            print(f"{name} screenshot saved.")
        except Exception as e:
            print(f"  Skip {name}: {e}")

    browser.close()
    print("Done.")
