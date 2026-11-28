"""Rendered browser smoke tests for the generated static dashboard."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]

def main():
    data = {key: json.loads((ROOT / 'registry' / f'{key}.yaml').read_text(encoding='utf-8'))
            for key in ('engines', 'dependencies', 'capabilities', 'skills', 'projects')}
    group_count = len({row['group'] for row in data['engines']})
    out = ROOT / "dist"
    screenshots = ROOT / "browser-evidence"
    screenshots.mkdir(exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for width, height in [(360, 800), (1440, 900)]:
            page = browser.new_page(viewport={"width": width, "height": height})
            errors = []
            page.on("pageerror", lambda exc: errors.append(str(exc)))
            page.goto((out / "index.html").as_uri())
            expect(page.get_by_role("heading", name="Command Center")).to_be_visible()
            expect(page.locator("#heading")).to_have_text("Архитектура")
            expect(page.locator(".branch")).to_have_count(group_count)
            expect(page.locator(".branch[open]")).to_have_count(1)
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), "page horizontal overflow"
            page.get_by_role("button", name="Свернуть всё").click()
            expect(page.locator(".branch[open]")).to_have_count(0)
            page.get_by_role("button", name="Развернуть всё").click()
            expect(page.locator(".branch[open]")).to_have_count(group_count)
            page.locator(".leaf button").filter(has_text="ECC").first.click()
            expect(page.locator("#heading")).to_have_text("Движки")
            expect(page.locator('details[data-engine="ecc"][open]')).to_be_visible()
            expect(page.locator('details[data-engine="ecc"]')).to_contain_text("Закреплённая ревизия")
            expect(page.locator('details[data-engine="ecc"] a')).to_have_attribute("href", "https://github.com/lolokeksu09/ECC")
            page.get_by_role("button", name="Сбросить").click()
            expect(page.locator(".entry")).to_have_count(len(data["engines"]))
            page.get_by_role("combobox", name="Статус").select_option("existing")
            expect(page.locator(".entry")).to_have_count(sum(e["status"] == "existing" for e in data["engines"]))
            expect(page.locator(".entry").first).to_contain_text("Репозиторий существует")
            page.get_by_role("searchbox").fill("__no_such_component_fixture__")
            expect(page.get_by_text("Ничего не найдено")).to_be_visible()
            page.get_by_role("button", name="Сбросить").click()
            page.get_by_role("combobox", name="Модуль").select_option("design")
            page.get_by_role("searchbox").fill("open-pencil/open-pencil")
            expect(page.locator(".entry")).to_have_count(1)
            expect(page.locator(".entry h3")).to_have_text("OpenPencil")
            page.get_by_role("button", name="Сбросить").click()
            page.screenshot(path=str(screenshots / f"catalog-{width}.png"))
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), "catalog horizontal overflow"
            page.locator('nav button[data-key="dependencies"]').click()
            expect(page.locator(".stage")).to_have_count(len(data["dependencies"]))
            page.locator("#stage-7 .deps button").first.click()
            expect(page.locator("#stage-3")).to_be_focused()
            page.locator("#stage-3 .engine-links button").filter(has_text="XIAS").click()
            expect(page.locator('details[data-engine="xias"][open]')).to_be_visible()
            for key in ("capabilities", "skills", "projects"):
                page.locator(f'nav button[data-key="{key}"]').click()
                expect(page.locator(".entry")).to_have_count(len(data[key]))
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), key + " overflow"
            page.locator('nav button[data-key="integrations"]').click()
            expect(page.locator("#heading")).to_have_text("Интеграции")
            expect(page.locator(".integration-card")).to_have_count(len(data["engines"]))
            expect(page.get_by_role("heading",name="Снимок публичных репозиториев")).to_be_visible()
            page.get_by_role("searchbox").fill("OpenPencil")
            page.locator('.integration-card details[data-integration="openpencil"] summary').click()
            expect(page.locator('details[data-integration="openpencil"]')).to_contain_text("История приёмки")
            page.locator('.integration-card').filter(has=page.get_by_role("heading",name="OpenPencil",exact=True)).get_by_text("Данные GitHub",exact=True).click()
            expect(page.locator('.integration-card').filter(has=page.get_by_role("heading",name="OpenPencil",exact=True))).to_contain_text("Доступность")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), "integration overflow"
            page.screenshot(path=str(screenshots / f"integrations-{width}.png"))
            page.locator('nav button[data-key="architecture"]').click()
            page.screenshot(path=str(screenshots / f"architecture-{width}.png"))
            assert not errors, errors
            print(f"PASS Chromium {width}x{height}: tree, detail, search, filters, empty state, roadmap, all sections, no horizontal overflow or uncaught errors")
            page.close()
        browser.close()

if __name__ == "__main__":
    main()
