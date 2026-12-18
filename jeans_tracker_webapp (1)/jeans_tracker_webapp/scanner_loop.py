import time
from datetime import datetime
from app import sanitize_fynd_and_images, crawl_next_brand_page, hydrate_missing_images, load_store, MAX_PAGES_PER_BRAND

print("=== SNATCHER Continuous Deep Brand Crawler ===")
print("Scrolling through ALL watched brands, pages & marketplaces (USA / EU / Asia + Shopify).")
print("Saves progress after every page and picks up where it left off. Press Ctrl+C to stop.\n")

sanitize_fynd_and_images()
step = 0

while True:
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        new_count = crawl_next_brand_page(max_pages_per_brand=MAX_PAGES_PER_BRAND)
        step += 1
        if step % 5 == 0:
            hydrate_missing_images()
        store = load_store()
        cs = store.get("crawl_state", {})
        print(
            f"[{ts}] Scrolled: {cs.get('last_brand', '?')} (p.{cs.get('last_page', 1)}) "
            f"| Cycle #{cs.get('cycle_number', 1)} "
            f"| Total items checked: {cs.get('total_items_checked', 0)} "
            f"| New matches: {new_count} "
            f"| Saved: {len(store.get('listings', []))}"
        )
    except Exception as exc:
        print(f"[{ts}] Crawl error: {exc} — continuing to next brand in 5s")
        time.sleep(5)
        continue
    # Short polite pause so sites don't rate-limit
    time.sleep(2.5)
