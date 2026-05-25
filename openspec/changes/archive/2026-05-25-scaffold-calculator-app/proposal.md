## Why

We need a fully working, highly robust arithmetic calculator app as a demonstration of **Spec-Driven Development (SDD)** compared to vibe coding for the IITM Workshop on Spec Driven Software Development. The application must feature a stunning, premium dark-themed UI while ensuring mathematically sound calculations, transparent error logging (e.g. division by zero), and keyboard compatibility. The stack must be lightweight: Python end-to-end (Flask) for routing and math computation, and vanilla HTML/CSS/JS for the client-side presentation, completely avoiding heavy modern Javascript build ecosystems to remain fast and accessible.

## What Changes

- Bootstrap a new **Flask** backend served with standard reload features in development.
- Implement a vanilla **HTML/CSS/JS** glassmorphic frontend which communicates with the backend via a JSON API.
- Add an API contract at `/calculate` mapping input fields (`num1`, `num2`, `operation`) to safe Python math execution.
- Establish clean developer conventions: `Makefile` targets (`install`, `dev`, `run`, `test`, `lint`, `format`) and a `pyproject.toml` file mapping standard linting (`ruff`), and testing (`pytest`).
- Include active component specs (`app-shell` and `calculator-logic`) alongside this change record to track design invariants.

## Capabilities

### New Capabilities
- **`app-shell`**: Project setup, entry point (`app.py`), styling resources, developer tooling (Makefile + pyproject.toml), and base web rendering.
- **`calculator-logic`**: Backend arithmetic API handling mathematical equations, stateful frontend grid capturing button/keyboard events, float precision handlers, and error response boundaries.

## Impact

- **Code**: Creates the app backend, assets, and specs. Introduces strict developer tooling configurations (`ruff`, `pytest`).
- **Dependencies (runtime)**: `flask>=3.0`, `python-dotenv>=1.0`.
- **Dependencies (dev)**: `pytest>=8.0`, `ruff>=0.6`.
- **Forward compatibility**: The design defines clean, atomic API contracts so any future capabilities (e.g., adding matrix math, calculation history database) can plug in cleanly as additive blueprints or service additions.
