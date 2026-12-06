# Design

The sitemap has one portfolio page in each language. The page menu points to stable section anchors. Desktop places the introduction beside the education card. Mobile stacks them in reading order, with the language controls visible at the top on both layouts.

The site serves static HTML, CSS and a small script. The generator uses a shared template and a language data file. The primary page is English, and the two alternative pages live in language directories. Document metadata and navigation are pre-rendered. Language controls use ordinary GET forms, with a small JavaScript enhancement to carry the current section fragment to the target page.

Static pages avoid a runtime translation dependency and work with JavaScript off. Three pages must be regenerated after changes, so the repository includes a reproducible build command. A single page per language keeps navigation predictable. Longer future project write-ups could justify separate pages.

The website stores no application data and has no form that collects visitor input.
