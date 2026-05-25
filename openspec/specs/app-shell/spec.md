# Active Spec: Application Shell

## Purpose
The wrapping application shell: project bootstrap (Flask), directory layout, developer tooling (Makefile + pyproject.toml), routing, templates, and static assets. The shell is the entry point for the calculator web interface.

## Requirements

### Requirement: Project Bootstrap
The codebase MUST contain a runnable Flask application at the root level (`app.py`). The following commands MUST succeed in a Python 3.12+ environment:

- `flask --app app run --debug` (or `make dev`) — starts the Flask dev server on port 5000 with auto-reload.
- `pytest` (or `make test`) — runs the test suite.
- `ruff check .` (or `make lint`) — lints the codebase.

There SHALL be no complex JS compilation or bundling system; the frontend is served entirely server-side.

#### Scenario: Running the dev server
- **WHEN** a developer runs `make dev`
- **THEN** the dev server starts on port 5000 and serving index page at `/`

### Requirement: Directory Layout
The repository SHALL organize code using the following clean, flat layout:

```
.
├── app.py                  # Flask application entry point and logic
├── Makefile                # Developer task runner
├── pyproject.toml          # PEP 621 project configuration
├── README.md               # Documentation
├── static/
│   └── style.css           # Vanilla CSS for styling
├── templates/
│   └── index.html          # Jinja2 template for calculator UI
└── tests/
    └── test_calculator.py  # pytest-based tests for backend and frontend routes
```

### Requirement: Routing and Presentation
The app factory / entry point MUST handle:
- **`GET /`**: Serve `templates/index.html` with a `200` status.
- Load stylesheet from `static/style.css` using Flask's `url_for` function.
- Be compatible with standard floating-point operations.

### Requirement: Developer Tooling
The system SHALL configure:
- **`pyproject.toml`** containing python dependency constraints (`flask>=3.0`, `python-dotenv>=1.0`, and dev dependencies `pytest>=8.0`, `ruff>=0.6`).
- **`Makefile`** with standard commands (`install`, `dev`, `run`, `test`, `lint`, `format`, `clean`).
- **`.gitignore`** covering `.venv/`, `__pycache__/`, `.pytest_cache/`, and `.ruff_cache/`.
