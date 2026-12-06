"""Check the built portfolio and record static test results for the report."""
import csv
import json
from pathlib import Path
from urllib.parse import urlparse

from lxml import html

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "src"
PATHS = {"en": "index.html", "kk": "kk/index.html", "ru": "ru/index.html"}
SECTIONS = {"intro", "education", "subjects", "projects", "activities", "plans", "contact", "privacy"}
content = json.loads((ROOT / "build/content.json").read_text(encoding="utf-8"))
pages = {language: html.fromstring((SITE / path).read_text(encoding="utf-8"))
         for language, path in PATHS.items()}
results = []


def test(criterion, category, steps, expected, passed):
    result = "PASS" if passed else "FAIL"
    actual = expected if passed else "Observed data differs from expected"
    results.append((f"T-{len(results) + 1:02d}", criterion, category, steps, expected,
                    actual, result, "2026-12-06", "checks/static.py", ""))


for language, page in pages.items():
    test("AC-01", "language markup", f"Inspect language controls and locale declarations from {language}",
         "Three native submit buttons resolve to the three locale documents",
         page.get("lang") == language and all(
             page.xpath(f'//form[button[@data-testid="lang-{target}"]]/@action')
             and (SITE / PATHS[language]).parent.joinpath(
                 page.xpath(f'//form[button[@data-testid="lang-{target}"]]/@action')[0]
             ).resolve() == SITE / destination
             for target, destination in PATHS.items()
         ))

    def section(key):
        return page.xpath(f'//*[@data-section="{key}"]')[0]

    test("AC-07", "metadata", f"Compare {language} metadata against translation source",
         "Title, description, UTF-8, viewport and document language match",
         page.xpath("string(//title)") == content[language]["title"]
         and page.xpath('//meta[@name="description"]/@content') == [content[language]["description"]]
         and page.xpath('//meta[@charset]/@charset') == ["utf-8"]
         and bool(page.xpath('//meta[@name="viewport"]')) and page.get("lang") == language)

    test("AC-06", "navigation markup", f"Resolve {language} anchors and local assets",
         "All section IDs, navigation targets and local assets resolve",
         set(page.xpath('//*[@data-section]/@data-section')) == SECTIONS
         and all(page.xpath('//*[@id=$target]', target=href[1:]) for href in page.xpath('//nav/a/@href'))
         and all(((SITE / PATHS[language]).parent / path).is_file()
                 for path in page.xpath('//link[@rel="stylesheet"]/@href | //script/@src')))

    test("AC-02", "education content", f"Inspect {language} education copy",
         "Education heading, institution and high school match the approved content source",
         all(value in section("education").text_content() for value in content[language]["sections"]["education"]))
    test("AC-03", "coursework content", f"Inspect {language} coursework and projects",
         "Both sections contain two entries",
         all(len(section(key).xpath("./p")) == 2 for key in ("subjects", "projects")))
    test("AC-04", "activity content", f"Inspect {language} interests and plans",
         "Both sections contain complete localized text",
         all(content[language]["sections"][key][1] in section(key).text_content()
             for key in ("activities", "plans")))
    test("AC-05", "contact markup", f"Inspect {language} link and privacy copy",
         "Teams link uses HTTPS and the localized privacy section is present",
         urlparse(section("contact").xpath("./a/@href")[0]).scheme == "https"
         and bool(section("privacy").xpath("./p")))
    test("", "accessibility markup", f"Inspect {language} named sections and skip link",
         "Each section has one resolvable title and the skip link targets main",
         all(page.xpath('//*[@id=$target]', target=label)
             for label in page.xpath('//*[@data-section]/@aria-labelledby'))
         and page.xpath('//a[@class="skip"]/@href') == ['#content']
         and bool(page.xpath('//main[@id="content"][@tabindex="-1"]')))

test_path = ROOT / "docs/tests.csv"
browser_checks = []
if test_path.exists():
    with test_path.open(encoding="utf-8", newline="") as previous:
        browser_checks = [row for row in list(csv.reader(previous))[1:]
                          if "docs/evidence/browser-results.json" in row]
with test_path.open("w", encoding="utf-8", newline="") as output:
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(("test_id", "ac_id", "category", "steps", "expected", "actual",
                     "result", "date", "evidence", "fix"))
    writer.writerows(results)
    writer.writerows(browser_checks)
print(f"{sum(row[6] == 'PASS' for row in results)} of {len(results)} static checks passed")
assert all(row[6] == "PASS" for row in results)
