"""Generate the three static portfolio pages in src/."""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = json.loads((ROOT / "build/content.json").read_text(encoding="utf-8"))
TEMPLATE = (ROOT / "build/page.html").read_text(encoding="utf-8")
LANGUAGES = {"kk": "Қазақша", "ru": "Русский", "en": "English"}
PATHS = {"en": "index.html", "kk": "kk/index.html", "ru": "ru/index.html"}


def render(language, page):
    relative_root = "" if language == "en" else "../"
    sections = page["sections"]
    controls = []
    for code, label in LANGUAGES.items():
        current = ' aria-current="page"' if code == language else ""
        controls.append(
            f'<form action="{relative_root}{PATHS[code]}">'
            f'<button type="submit" lang="{code}" data-testid="lang-{code}"{current}>'
            f'{escape(label)}</button></form>'
        )
    links = [
        f'<a href="#{key}">{escape(sections[key][0])}</a>'
        for key in ("education", "subjects", "projects", "activities", "plans", "contact")
    ]

    def section(key):
        heading, *paragraphs = sections[key]
        level = 1 if key == "intro" else 2
        link = ""
        if key == "contact":
            link = f'<a class="contact-link" href="https://teams.microsoft.com/">{escape(paragraphs.pop())} ↗</a>'
        body = "\n".join(f"<p>{escape(line)}</p>" for line in paragraphs)
        return (
            f'<section id="{key}" data-section="{key}" aria-labelledby="heading-{key}" class="panel">'
            f'<h{level} id="heading-{key}">{escape(heading)}</h{level}>\n{body}\n{link}</section>'
        )

    return TEMPLATE.format(
        lang=language, root=relative_root, title=escape(page["title"]),
        description=escape(page["description"]), skip=escape(page["skip"]),
        navigation_label=escape(page["navigation"]), language_label=escape(page["languages"]),
        controls="\n".join(controls), navigation="\n".join(links),
        opening="\n".join(map(section, ("intro", "education"))),
        work="\n".join(map(section, ("subjects", "projects", "activities", "plans"))),
        closing="\n".join(map(section, ("contact", "privacy"))),
    )


for code, page in CONTENT.items():
    output = ROOT / "src" / PATHS[code]
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render(code, page), encoding="utf-8")
