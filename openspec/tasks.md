# Task Breakdown — OpenSpec Calculator

> Step-by-step implementation tasks derived from the specification and technical plan.

## Phase 1: Project Setup
- [x] Initialize project directory structure
- [x] Create `requirements.txt` with Flask dependency
- [x] Create `.gitignore` for Python projects
- [x] Set up Git repository

## Phase 2: Backend Implementation
- [x] Create `app.py` with Flask application
- [x] Implement `GET /` route to serve calculator page
- [x] Implement `POST /calculate` route
  - [x] Parse JSON request body
  - [x] Validate required fields (num1, num2, operation)
  - [x] Validate number format (float conversion)
  - [x] Implement addition operation
  - [x] Implement subtraction operation
  - [x] Implement multiplication operation
  - [x] Implement division operation
  - [x] Handle division by zero error
  - [x] Handle invalid operation error
  - [x] Return JSON response with result or error

## Phase 3: Frontend — HTML Structure
- [x] Create `templates/index.html`
- [x] Add display section (expression + result)
- [x] Create button grid layout (4×5)
  - [x] Function buttons: AC, +/−, %
  - [x] Number buttons: 0-9
  - [x] Operator buttons: ÷, ×, −, +
  - [x] Decimal button: .
  - [x] Equals button: =
  - [x] Wide zero button (spans 2 columns)

## Phase 4: Frontend — Styling
- [x] Create `static/style.css`
- [x] Implement dark gradient background
- [x] Add animated background orbs
- [x] Style calculator body with glassmorphism
- [x] Style display (expression line + result line)
- [x] Style number buttons
- [x] Style function buttons (purple tint)
- [x] Style operator buttons (pink tint)
- [x] Style equals button (gradient)
- [x] Add hover effects
- [x] Add press animations (scale)
- [x] Add ripple effect
- [x] Implement responsive layout for mobile

## Phase 5: Frontend — JavaScript Logic
- [x] Implement state variables (currentNumber, previousNumber, operator, resetFlag)
- [x] Implement `appendNumber()` function
- [x] Implement `appendDecimal()` function
- [x] Implement `setOperator()` function
- [x] Implement `clearAll()` function
- [x] Implement `toggleSign()` function
- [x] Implement `percentage()` function
- [x] Implement `calculate()` function with API call
- [x] Handle API success response
- [x] Handle API error response
- [x] Handle network errors
- [x] Format result (remove trailing zeros)
- [x] Implement keyboard event listener
  - [x] Number keys (0-9)
  - [x] Decimal key (.)
  - [x] Operator keys (+, -, *, /)
  - [x] Enter/= key
  - [x] Escape key
  - [x] Backspace key

## Phase 6: Documentation
- [x] Write `README.md` with usage instructions
- [x] Write `openspec/constitution.md`
- [x] Write `openspec/spec.md`
- [x] Write `openspec/technical_plan.md`
- [x] Write `openspec/tasks.md` (this document)

## Phase 7: Testing & Deployment
- [x] Test all 4 arithmetic operations via UI
- [x] Test division by zero handling
- [x] Test keyboard input
- [x] Test on mobile viewport
- [x] Commit and push to repository
