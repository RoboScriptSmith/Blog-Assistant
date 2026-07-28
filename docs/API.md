# Blog-Assistant REST API Reference

Base URL: `http://localhost:8000/api/v1`

## Endpoints

### `GET /health`
Returns service status and UTC timestamp.

### `GET /presets`
Lists available tone presets (`technical`, `executive`, `tutorial`, `conversational`).

### `POST /outline`
Generates a problem statement and parsed Table of Contents sections.

### `POST /generate`
Executes the full workflow and returns Markdown along with SEO and readability metrics.

### `POST /analyze`
Audits arbitrary Markdown content against target keywords and returns SEO density, readability grade, and a suggested meta description.

### `POST /export`
Renders content into YAML-frontmatter Markdown (`md`), semantic `html`, or `json`.
