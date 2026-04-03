"""
Scraper de la API de GF Memories Classic via Playwright.
Navega la web real e intercepta las respuestas de la API.
"""

import asyncio
import json
import sys
from pathlib import Path
from playwright.async_api import async_playwright

BASE = "https://classic.gfmemories.com/database"
API_BASE = "classicapi.gfmemories.com"
DATA_DIR = Path(__file__).parent / "game_data"
DATA_DIR.mkdir(exist_ok=True)


async def scrape_paginated(page, nav_url, api_keyword, max_pages=500):
    """Navigate to a page, intercept API response, then click next until done."""
    all_data = []
    captured = asyncio.Event()
    last_response = {}

    async def on_response(resp):
        if API_BASE in resp.url and api_keyword in resp.url:
            try:
                last_response["data"] = await resp.json()
                last_response["url"] = resp.url
            except:
                pass
            captured.set()

    page.on("response", on_response)

    # First page load
    await page.goto(nav_url, wait_until="networkidle", timeout=30000)
    await captured.wait()
    captured.clear()

    pg = 1
    while pg <= max_pages:
        data = last_response.get("data", {})
        if isinstance(data, dict):
            items = data.get("items", data.get("data", []))
        elif isinstance(data, list):
            items = data
        else:
            break

        if not items:
            break

        all_data.extend(items)
        print(f"  Page {pg}: +{len(items)} (total: {len(all_data)})", flush=True)

        # Try clicking "next page" button
        next_btn = page.locator('button:has-text("下一頁"), button:has-text("Next"), [aria-label="Next"], button >> text=/next/i, button >> text=/下一頁/')
        try:
            count = await next_btn.count()
            if count == 0:
                break

            # Check if the next button is disabled
            btn = next_btn.first
            is_disabled = await btn.is_disabled()
            if is_disabled:
                break

            last_response.clear()
            captured.clear()
            await btn.click()

            # Wait for the API response
            try:
                await asyncio.wait_for(captured.wait(), timeout=15)
            except asyncio.TimeoutError:
                print(f"  Timeout waiting for page {pg + 1}")
                break

            pg += 1
            await asyncio.sleep(0.1)

        except Exception as e:
            print(f"  No more pages or error: {e}")
            break

    page.remove_listener("response", on_response)
    return all_data


async def scrape_items_by_type(page, item_type, type_name):
    """Scrape items for a specific type using URL manipulation."""
    all_items = []
    captured_items = []

    async def on_response(resp):
        if API_BASE in resp.url and "find-items" in resp.url:
            try:
                data = await resp.json()
                items = data.get("items", [])
                captured_items.clear()
                captured_items.extend(items)
            except:
                pass

    page.on("response", on_response)

    pg = 1
    while True:
        url = f"{BASE}/list-items/{item_type}?page={pg}"
        captured_items.clear()

        # Navigate with page param in the frontend URL
        # Actually the frontend handles pagination via buttons, let's use JS to call the API
        script = f"""
        async () => {{
            const resp = await fetch('https://classicapi.gfmemories.com/api/v1/items/find-items?page={pg}&limit=50&item_type={item_type}&min_lvl=0&max_lvl=200&lang=en');
            return await resp.json();
        }}
        """
        try:
            data = await page.evaluate(script)
            items = data.get("items", [])
            if not items:
                break
            all_items.extend(items)
            print(f"  {type_name} page {pg}: +{len(items)} (total: {len(all_items)})", flush=True)
            pg += 1
            await asyncio.sleep(0.15)
        except Exception as e:
            print(f"  Error: {e}")
            break

    page.remove_listener("response", on_response)
    return all_items


async def main():
    sys.stdout.reconfigure(encoding="utf-8")
    print("GF Memories Classic Database Scraper")
    print(f"Output: {DATA_DIR}\n")

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()

        # Visit the site first to establish cookies/session
        await page.goto(BASE, wait_until="networkidle", timeout=30000)
        print("Browser ready!\n")

        # === ITEMS (all, via JS fetch from the page context) ===
        print("=== ITEMS ===")
        all_items = []
        pg = 1
        while True:
            data = await page.evaluate(f"""
            async () => {{
                const resp = await fetch('https://classicapi.gfmemories.com/api/v1/items/find-items?page={pg}&limit=50&item_type=0&min_lvl=0&max_lvl=200&lang=en');
                if (!resp.ok) return null;
                return await resp.json();
            }}
            """)
            if not data:
                break
            items = data.get("items", [])
            if not items:
                break
            all_items.extend(items)
            print(f"  Page {pg}: +{len(items)} (total: {len(all_items)})", flush=True)
            pg += 1
            await asyncio.sleep(0.15)

        with open(DATA_DIR / "items_all.json", "w", encoding="utf-8") as f:
            json.dump(all_items, f, ensure_ascii=False)
        print(f"Saved {len(all_items)} items\n")

        # === MONSTERS ===
        print("=== MONSTERS ===")
        all_monsters = []
        pg = 1
        while True:
            data = await page.evaluate(f"""
            async () => {{
                const resp = await fetch('https://classicapi.gfmemories.com/api/v1/monsters?page={pg}&limit=50&lang=en');
                if (!resp.ok) return null;
                return await resp.json();
            }}
            """)
            if not data:
                break
            monsters = data.get("data", [])
            if not monsters:
                break
            all_monsters.extend(monsters)
            print(f"  Page {pg}: +{len(monsters)} (total: {len(all_monsters)})", flush=True)
            pg += 1
            await asyncio.sleep(0.15)

        with open(DATA_DIR / "monsters_all.json", "w", encoding="utf-8") as f:
            json.dump(all_monsters, f, ensure_ascii=False)
        print(f"Saved {len(all_monsters)} monsters\n")

        # === TITLES ===
        print("=== TITLES ===")
        all_titles = []
        pg = 1
        while True:
            data = await page.evaluate(f"""
            async () => {{
                const resp = await fetch('https://classicapi.gfmemories.com/api/v1/titles?page={pg}&limit=50&lang=en');
                if (!resp.ok) return null;
                return await resp.json();
            }}
            """)
            if not data:
                break
            titles = data.get("data", [])
            if not titles:
                break
            all_titles.extend(titles)
            print(f"  Page {pg}: +{len(titles)} (total: {len(all_titles)})", flush=True)
            pg += 1
            await asyncio.sleep(0.15)

        with open(DATA_DIR / "titles_all.json", "w", encoding="utf-8") as f:
            json.dump(all_titles, f, ensure_ascii=False)
        print(f"Saved {len(all_titles)} titles\n")

        await browser.close()

    # === BUILD LOOKUP FILES ===
    print("=== BUILDING LOOKUPS ===")

    item_lookup = {}
    for item in all_items:
        names = item.get("item_name", {})
        item_lookup[str(item.get("item_id", ""))] = {
            "name_en": names.get("en", ""),
            "name_es": names.get("es", ""),
            "level": item.get("level"),
            "item_type": item.get("item_type"),
            "quality": item.get("quality"),
        }
    with open(DATA_DIR / "item_lookup.json", "w", encoding="utf-8") as f:
        json.dump(item_lookup, f, ensure_ascii=False)
    print(f"Item lookup: {len(item_lookup)} entries")

    monster_lookup = {}
    for m in all_monsters:
        names = m.get("monster_name", {})
        monster_lookup[str(m.get("id", ""))] = {
            "name_en": names.get("en", m.get("default_name", "")),
            "name_es": names.get("es", ""),
            "level": m.get("level"),
            "hp": m.get("health_points"),
        }
    with open(DATA_DIR / "monster_lookup.json", "w", encoding="utf-8") as f:
        json.dump(monster_lookup, f, ensure_ascii=False)
    print(f"Monster lookup: {len(monster_lookup)} entries")

    title_lookup = {}
    for t in all_titles:
        names = t.get("name", {})
        bonus = t.get("bonus", {})
        title_lookup[str(t.get("id", ""))] = {
            "name_en": names.get("en", ""),
            "name_es": names.get("es", ""),
            "bonus_en": bonus.get("en", ""),
        }
    with open(DATA_DIR / "title_lookup.json", "w", encoding="utf-8") as f:
        json.dump(title_lookup, f, ensure_ascii=False)
    print(f"Title lookup: {len(title_lookup)} entries")

    print(f"\n=== SCRAPE COMPLETE ===")
    print(f"Items:    {len(all_items)}")
    print(f"Monsters: {len(all_monsters)}")
    print(f"Titles:   {len(all_titles)}")


if __name__ == "__main__":
    asyncio.run(main())
