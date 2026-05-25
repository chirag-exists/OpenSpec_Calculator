# Constitution — OpenSpec Calculator

> The foundational rules and principles that govern the development of this calculator application.

## Core Principles

### 1. Simplicity First
- The calculator must be easy to use with minimal learning curve.
- The UI should be intuitive — a user should know how to operate it within 5 seconds.

### 2. Correctness Above All
- Every arithmetic operation must produce mathematically correct results.
- Edge cases (division by zero, overflow) must be handled gracefully — never crash.

### 3. Clean Separation of Concerns
- The backend handles all computation logic. The frontend handles all presentation logic.
- The frontend NEVER performs arithmetic — it delegates to the backend API.

### 4. Error Transparency
- All errors must be communicated clearly to the user.
- No silent failures. No ambiguous error states.

### 5. Accessibility & Responsiveness
- The application must be usable on both desktop and mobile devices.
- Keyboard input must be supported alongside button clicks.

### 6. Minimal Dependencies
- Use only what is necessary. Flask for the backend, vanilla HTML/CSS/JS for the frontend.
- No heavy frameworks, no unnecessary npm packages.

### 7. Developer Experience
- Code must be well-documented with clear comments.
- File structure must be logical and easy to navigate.
- Another developer should be able to understand the codebase in under 10 minutes.
