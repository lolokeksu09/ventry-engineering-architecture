"""Rendered browser smoke tests for the generated static dashboard."""
import json
import sys
import tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from scripts.generate_dashboard import render
from scripts.dependency_graph import build_graph
from scripts.workflow_center import build_workflow

def main():
    data = {key: json.loads((ROOT / 'registry' / f'{key}.yaml').read_text(encoding='utf-8'))
            for key in ('engines', 'dependencies', 'capabilities', 'skills', 'projects')}
    tasks = build_workflow(data, build_graph(data))["tasks"]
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
            page.get_by_role("combobox", name="Статус").select_option("integrated")
            expect(page.locator(".entry")).to_have_count(sum(e["status"] == "integrated" for e in data["engines"]))
            expect(page.locator(".entry").first).to_contain_text("Подключён")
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
            page.locator('nav button[data-key="graph"]').click()
            expect(page.locator("#heading")).to_have_text("Граф")
            expect(page.locator("#graph-focus h3")).to_have_text("01 Фундамент")
            expect(page.locator(".incoming [data-node='stage:0']")).to_be_visible()
            expect(page.locator(".outgoing [data-node='stage:3']")).to_be_visible()
            if width > 980:
                expect(page.locator(".graph-wire").first).to_be_attached()
                expect(page.locator(".graph-wire")).to_have_count(page.locator(".graph-node").count())
            page.locator(".outgoing [data-node='stage:3']").click()
            expect(page.locator("#graph-focus h3")).to_have_text("03 Дизайн и QA")
            page.get_by_role("button",name="Назад по графу").click()
            expect(page.locator("#graph-focus h3")).to_have_text("01 Фундамент")
            page.get_by_role("combobox",name="Тип связи").select_option("prerequisite")
            expect(page.locator(".graph-node[data-edge='stage-component']")).to_have_count(0)
            page.get_by_role("combobox",name="Тип узла").select_option("engine")
            page.get_by_role("searchbox",name="Поиск узла графа").fill("OpenPencil")
            page.get_by_role("combobox",name="Выбрать узел").select_option("engine:openpencil")
            expect(page.locator("#graph-focus h3")).to_have_text("OpenPencil")
            page.get_by_role("combobox",name="Тип связи").select_option("")
            expect(page.locator(".outgoing [data-node='capability:design-layout']")).to_be_visible()
            page.get_by_role("button",name="Открыть в каталоге").click()
            expect(page.locator('details[data-engine="openpencil"][open]')).to_be_visible()
            page.locator('nav button[data-key="graph"]').click()
            page.get_by_role("button",name="Сбросить граф").click()
            page.get_by_role("combobox",name="Тип узла").select_option("stage")
            page.get_by_role("combobox",name="Выбрать узел").select_option("stage:8")
            expect(page.locator(".graph-impact button")).to_have_count(8)
            page.get_by_role("searchbox",name="Поиск узла графа").fill("__missing_graph_fixture__")
            expect(page.get_by_role("combobox",name="Выбрать узел")).to_be_disabled()
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), "graph horizontal overflow"
            page.get_by_role("button",name="Сбросить граф").click()
            page.screenshot(path=str(screenshots / f"graph-{width}.png"))
            print(f"PASS Chromium {width}: graph navigation, edge filtering, search, prerequisites, catalog and empty state")
            page.locator('nav button[data-key="quality"]').click()
            expect(page.locator("#heading")).to_have_text("Качество")
            expect(page.get_by_role("heading",name="Безопасность этой панели")).to_be_visible()
            expect(page.get_by_role("heading",name="CI собственных репозиториев")).to_be_visible()
            expect(page.get_by_role("heading",name="Инженерная приёмка")).to_be_visible()
            page.get_by_role("combobox",name="Фильтр CI").select_option("NOT RUN")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), "quality horizontal overflow"
            page.get_by_role("button",name="Открыть центр интеграций").click()
            expect(page.locator("#heading")).to_have_text("Интеграции")
            page.locator('nav button[data-key="quality"]').click()
            page.screenshot(path=str(screenshots / f"quality-{width}.png"))
            page.locator('nav button[data-key="workflow"]').click()
            expect(page.locator("#heading")).to_have_text("Задачи")
            expect(page.locator(".work-task")).to_have_count(len(data["dependencies"]))
            labels = {"ready": "Можно планировать", "blocked": "Заблокировано", "active": "В работе", "complete": "Принято"}
            for task in tasks:
                expect(page.locator(f'.work-task[data-task="{task["id"]}"]')).to_contain_text(labels[task["state"]])
            expect(page.locator('.work-task[data-task="8"]')).to_contain_text("Заблокировано")
            page.get_by_role("combobox",name="Состояние задачи").select_option("ready")
            expect(page.locator(".work-task")).to_have_count(sum(t["state"] == "ready" for t in tasks))
            page.get_by_role("combobox",name="Состояние задачи").select_option("")
            page.locator('.work-task[data-task="1"]').get_by_role("button",name="Рабочий пакет").click()
            assert "Критерий приёмки" in page.locator("#work-draft").input_value()
            draft=page.get_by_role("link",name="Открыть черновик Issue на GitHub")
            assert draft.get_attribute("href").startswith("https://github.com/lolokeksu09/ventry-engineering-architecture/issues/new?")
            page.get_by_role("button",name="Выделить текст").click()
            assert page.locator("#work-draft").evaluate("e => e.selectionEnd === e.value.length")
            page.get_by_role("button",name="GitHub Issues / PR").click()
            expect(page.locator(".work-task").first).to_be_visible()
            page.get_by_role("searchbox",name="Поиск задач").fill("__missing_work_fixture__")
            expect(page.get_by_text("Нет записей по фильтру.")).to_be_visible()
            page.get_by_role("searchbox",name="Поиск задач").fill("")
            page.get_by_role("button",name="План работ").click()
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), "workflow horizontal overflow"
            page.screenshot(path=str(screenshots / f"workflow-{width}.png"))
            page.locator('nav button[data-key="architecture"]').click()
            page.screenshot(path=str(screenshots / f"architecture-{width}.png"))
            assert not errors, errors
            print(f"PASS Chromium {width}x{height}: tree, detail, search, filters, empty state, roadmap, all sections, no horizontal overflow or uncaught errors")
            page.close()
        # A separate synthetic page exercises populated observations without publishing fixtures.
        at="2026-11-28T17:00:00Z"
        revision="a"*40
        row={"repo":"lolokeksu09/ecc","availability":"available","metadata_result":"ok",
             "default_branch":"main","updated_at":at,"pushed_at":at,"open_issues_and_prs":3,
             "release_result":"ok","release":{"id":12,"tag":"v-fixture","published_at":at},
             "head_result":"ok","head_sha":revision,"ci_result":"ok",
             "runs":[{"id":42,"head_sha":revision,"status":"completed","conclusion":"success","updated_at":at,"workflow_id":7,"event":"push","run_attempt":1,"timing_result":"ok","timing":{"wall_seconds":432,"runner_seconds":705,"active_jobs":3,"longest_job_seconds":426}}],
             "issues_result":"ok","issues":[{"number":5,"updated_at":at}],"prs_result":"ok","prs":[{"number":8,"updated_at":at}]}
        summary={"at":at,"total":1,"available":1,"archived":0,"unverified":0}
        snapshot={"version":1,"collected_at":at,"summary":summary,"history":[summary],"repos":{"lolokeksu09/ecc":row}}
        evidence=[{"engine":"ecc","revision":revision,"at":at,"gate":"Fixture gate","result":"PASS","url":"https://github.com/lolokeksu09/ecc/actions/runs/42"}]
        with tempfile.TemporaryDirectory() as tmp:
            fixture=Path(tmp)/"index.html"
            quality={"version":1,"checked_at":at,"revision":revision,
                     "checks":[{"id":"html-boundary","status":"PASS","scope":"Fixture"}],
                     "dependency_audit":{"status":"FAIL","packages":[{"name":"example","version":"1.0","state":"FAIL","advisories":["GHSA-fixture"]}]}}
            fixture.write_text(render(data,snapshot,evidence,quality),encoding="utf-8")
            page=browser.new_page(viewport={"width":360,"height":800})
            errors=[]
            page.on("pageerror",lambda exc:errors.append(str(exc)))
            page.goto(fixture.as_uri())
            page.locator('nav button[data-key="integrations"]').click()
            expect(page.locator(".sync-overview")).to_contain_text("2026-11-28 17:00:00 UTC")
            page.get_by_text("История снимков (до 14 дней)",exact=True).click()
            expect(page.locator(".sync-overview details")).to_contain_text("Доступны: 1")
            page.get_by_role("searchbox").fill("ECC")
            card=page.locator(".integration-card").filter(has=page.get_by_role("heading",name="ECC",exact=True))
            card.get_by_text("Критерии и свидетельства",exact=True).click()
            expect(card).to_contain_text("PASS · Fixture gate")
            expect(card.get_by_role("link",name="Свидетельство")).to_have_attribute("href",evidence[0]["url"])
            card.get_by_text("Данные GitHub",exact=True).click()
            expect(card).to_contain_text("v-fixture")
            expect(card).to_contain_text("Успешно")
            expect(card.get_by_role("link",name="CI #42")).to_have_attribute("href","https://github.com/lolokeksu09/ecc/actions/runs/42")
            expect(card.get_by_role("link",name="#5",exact=True)).to_have_attribute("href","https://github.com/lolokeksu09/ecc/issues/5")
            expect(card.get_by_role("link",name="#8",exact=True)).to_have_attribute("href","https://github.com/lolokeksu09/ecc/pull/8")
            expect(card).to_contain_text("Подключён")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), "populated integration overflow"
            assert not errors,errors
            page.locator('nav button[data-key="quality"]').click()
            page.get_by_role("combobox",name="Фильтр CI").select_option("PASS")
            expect(page.locator(".quality-repo[data-repo]")).to_have_count(1)
            expect(page.locator("[data-timing-repo=\'lolokeksu09/ecc\']")).to_contain_text("7 мин 12 с")
            expect(page.locator("[data-timing-repo=\'lolokeksu09/ecc\']")).to_contain_text("11 мин 45 с")
            expect(page.locator(".quality-repo[data-repo='lolokeksu09/ecc']")).to_contain_text("PASS")
            expect(page.get_by_text("GHSA-fixture",exact=True)).to_be_visible()
            expect(page.get_by_text("ECC · Fixture gate",exact=True)).to_be_visible()
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            assert not errors, errors
            page.locator('nav button[data-key="workflow"]').click()
            page.get_by_role("button",name="GitHub Issues / PR").click()
            page.get_by_role("combobox",name="Состояние задачи").select_option("observed")
            expect(page.locator(".work-task")).to_have_count(2)
            expect(page.locator(".work-task[data-kind='issues']").get_by_role("link",name="#5",exact=True)).to_have_attribute("href","https://github.com/lolokeksu09/ecc/issues/5")
            expect(page.locator(".work-task[data-kind='prs']").get_by_role("link",name="#8",exact=True)).to_have_attribute("href","https://github.com/lolokeksu09/ecc/pull/8")
            assert not errors, errors
            page.evaluate("""() => {
                window.__blockedTest = 0;
                window.__policyViolations = [];
                document.addEventListener("securitypolicyviolation", e => {
                    window.__policyViolations.push(e.effectiveDirective);
                });
                const script = document.createElement("script");
                script.textContent = "window.__blockedTest = 1";
                document.body.append(script);
            }""")
            page.wait_for_function("window.__policyViolations.some(x => x.startsWith('script-src'))")
            assert page.evaluate("window.__blockedTest === 0"), "unapproved inline script executed"
            assert not errors, errors
            print("PASS Chromium CSP blocks unapproved inline script")
            print("PASS Chromium populated GitHub snapshot, acceptance evidence and quality fixture")
            page.close()
        browser.close()

if __name__ == "__main__":
    main()
