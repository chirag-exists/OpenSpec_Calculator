## Context

This is the initial implementation of the OpenSpec Calculator. The codebase is designed to serve as a benchmark comparing a loosely designed "vibe-coded" app with a professional, fully-tested "Spec-Driven Developed" app. The design constraints are:
1. Premium dark-themed aesthetic that wows the user immediately.
2. Complete mathematical correctness with transparent error reporting (e.g. division by zero).
3. A lightweight, simple technology stack with zero runtime overhead or build pipelines.

## Goals / Non-Goals

**Goals:**
- A runnable Flask app with a standard developer environment (`Makefile`).
- Complete separation of concerns: presentation is strictly frontend (HTML/CSS/JS), arithmetic is strictly backend (Python API).
- 100% correct float mathematics with clean decimal truncation (10 decimals, trailing zeros removed).
- Complete keyboard event support and micro-animations for high-fidelity interactive engagement.
- Full automated test suite verifying core calculations and validation boundaries.

**Non-Goals:**
- Calculation history persistence in a database (kept in-memory / UI session state).
- Multi-user authentication, scientific equations, or matrix math.
- Node.js compilation, npm scripts, webpack, or modern JS bundlers.

## Decisions

### D1. Web framework: Flask 3.x
- **Why**: Extremely simple to bootstrap, perfect for hosting single-page apps alongside clean JSON API routes.
- **Why not Django / FastAPI**: Too heavy for a single API endpoint. Flask provides exactly the right scale with minimal code.

### D2. Styling and Interactivity: custom HSL CSS & Vanilla JS
- **Why**: Custom CSS gives full visual control over modern aesthetics (glassmorphism, background floating decorative gradient orbs, scaling translations on hover/click, and ripple effects) without bloated utility classes. Vanilla JavaScript provides fast event listeners for button and keyboard clicks without any bundler pipeline overhead.
- **Micro-animations**: Scale translation `transform: scale(0.95)` on active press, keyframe-driven background float animations, hover glows, and soft color transitions.

### D3. Separation of Concerns
- The backend owns 100% of arithmetic calculations (`add`, `subtract`, `multiply`, `divide`).
- The frontend client owns 100% of button layouts, key listeners, state variables, and network requests.
- **Why**: Strictly enforces that the UI never carries raw math processing logic. This decouples calculation changes from UI changes.

### D4. Number precision & formatting
- Floating-point results are limited to 10 decimal places using `toFixed(10)` and then parsed back to strings to strip trailing decimal zeros (e.g., `12.5000000000` is parsed cleanly to `12.5`).
- Multi-decimal entry is protected at the UI boundary.

### D5. Tooling: Makefile + pyproject.toml + ruff + pytest
- **Ruff**: For lightning-fast formatting and linting.
- **Pytest**: Full integration coverage for routes and exceptions.
- **Makefile**: Standardized entry points (`make dev`, `make run`, `make test`, `make lint`) so that setup and continuous integration are perfectly discoverable.

## Risks / Trade-offs

- **[Risk] Float arithmetic precision in Python.** -> Mitigation: standard Python floating-point operations are reliable for basic arithmetic; decimal-to-string conversion handles rounding and trailing representations cleanly.
- **[Trade-off] High-fidelity styling requires verbose CSS.** -> Mitigation: keeping style sheets cleanly formatted and modularized under `static/style.css` ensures code readability.
