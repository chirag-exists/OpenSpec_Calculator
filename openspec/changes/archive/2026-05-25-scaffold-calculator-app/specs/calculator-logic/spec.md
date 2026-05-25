# Active Spec: Calculator Logic & API

## Purpose
This specification defines the functional arithmetic requirements, user interaction state, API contract, and error-handling behaviors of the calculator.

## Requirements

### Requirement: Arithmetic Operations
The backend MUST support four core operations via a POST JSON API:

| Operation      | ID         | Symbol | Formula             |
|----------------|------------|--------|---------------------|
| Addition       | `add`      | `+`    | `a + b`             |
| Subtraction    | `subtract` | `−`    | `a - b`             |
| Multiplication | `multiply` | `×`    | `a * b`             |
| Division       | `divide`   | `÷`    | `a / b` (b != 0)    |

#### Scenario: Basic computation succeeds
- **WHEN** a POST request is sent to `/calculate` with `num1=10`, `num2=5`, and `operation="multiply"`
- **THEN** the API returns HTTP 200 with `{ "result": 50.0 }`

### Requirement: Precision and Formatting
- Maximum display precision MUST be limited to 10 decimal places.
- Trailing zeros after a decimal point MUST be stripped (e.g. `5.2000` is formatted as `5.2`).
- Decimal point inputs MUST be validated to avoid multiple decimal points (e.g. `5..5` is illegal).

### Requirement: Frontend State & Button Grid
The frontend UI MUST implement:
- **Display**: A two-line display panel.
  - Line 1: Expression display showing historical steps (e.g., `12 +`).
  - Line 2: Prominent results display.
- **Button Grid Layout**: A 4x5 grid for number entries, decimal points, clear commands, negation, percentage, and mathematical operators.
- **Interactivity State**:
  - `currentNumber`: Currently inputted value as a string.
  - `previousNumber`: Store for the first operand.
  - `currentOperator`: Operation selected.
  - `shouldResetDisplay`: Flag to clear result line on next key input.

### Requirement: Keyboard Support
The frontend MUST capture keydown events and trigger their respective button clicks:
- Digits `0-9` → Enter digit.
- `.` → Enter decimal.
- `+`, `-`, `*`, `/` → Select operation.
- `Enter` / `=` → Calculate.
- `Escape` → Clear all (`AC`).
- `Backspace` → Delete last character.

---

## API Contract

### Route: `POST /calculate`
Performs computation and returns JSON payload.

**Request Payload:**
```json
{
  "num1": 42.5,
  "num2": 2,
  "operation": "multiply"
}
```

**Success Response (HTTP 200):**
```json
{
  "result": 85.0
}
```

---

## Error Handling

The application MUST handle edge cases robustly without crashing.

| Error Scenario | HTTP Code | JSON Error Payload |
|----------------|-----------|--------------------|
| Division by zero | 400 | `{"error": "Division by zero"}` |
| Missing fields | 400 | `{"error": "Missing required fields"}` |
| Invalid number format | 400 | `{"error": "Invalid number format"}` |
| Invalid operation type | 400 | `{"error": "Invalid operation"}` |
| Network error (fetch fails) | - | Displays "Error" on the display's result line |
