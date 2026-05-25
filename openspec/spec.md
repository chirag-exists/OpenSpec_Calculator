# Specification — OpenSpec Calculator

> Detailed functional and non-functional requirements for the calculator application.

## 1. Functional Requirements

### 1.1 Operations
The calculator MUST support the following operations:

| Operation      | Symbol | API Value    | Description                |
|----------------|--------|--------------|----------------------------|
| Addition       | +      | `add`        | Sum of two numbers         |
| Subtraction    | −      | `subtract`   | Difference of two numbers  |
| Multiplication | ×      | `multiply`   | Product of two numbers     |
| Division       | ÷      | `divide`     | Quotient of two numbers    |

### 1.2 Input Handling
- Users can input numbers `0-9` and a decimal point `.`
- Numbers can be negative (toggle sign with +/− button)
- Percentage conversion (÷ 100) via the `%` button
- Maximum display precision: 10 decimal places
- Trailing zeros after decimal are removed

### 1.3 Display
- **Expression line**: Shows the previous number and selected operator (e.g., `42 +`)
- **Result line**: Shows the current input or computed result
- Clear button (`AC`) resets everything to initial state (`0`)

### 1.4 Calculation Flow
1. User enters first number
2. User selects an operator
3. User enters second number
4. User presses `=` to compute
5. Result is displayed; expression line shows the full equation

### 1.5 Chaining Operations
- After a result, selecting a new operator uses the result as the first operand
- This allows `2 + 3 = 5`, then `× 4 = 20` without re-entering 5

### 1.6 Keyboard Support
| Key           | Action          |
|---------------|-----------------|
| `0-9`         | Append digit    |
| `.`           | Append decimal  |
| `+`           | Set add         |
| `-`           | Set subtract    |
| `*`           | Set multiply    |
| `/`           | Set divide      |
| `Enter` / `=` | Calculate       |
| `Escape`      | Clear all       |
| `Backspace`   | Delete last digit |

---

## 2. Non-Functional Requirements

### 2.1 Performance
- API response time: < 100ms for any operation
- UI must feel instant — no perceptible delay between button press and display update

### 2.2 Reliability
- The app must handle all edge cases without crashing
- Backend must return appropriate HTTP status codes

### 2.3 UI/UX
- Dark-themed design for reduced eye strain
- Color-coded buttons: numbers, operators, functions, equals
- Smooth animations on button press (scale + ripple)
- Glassmorphism design aesthetic
- Mobile-responsive layout

---

## 3. Error Handling

| Error Case              | Expected Behavior                                      |
|-------------------------|--------------------------------------------------------|
| Division by zero        | Return `400` with `{"error": "Division by zero"}`      |
| Invalid operation       | Return `400` with `{"error": "Invalid operation"}`     |
| Missing fields          | Return `400` with `{"error": "Missing required fields"}` |
| Invalid number format   | Return `400` with `{"error": "Invalid number format"}` |
| Network error           | Display "Error" on the calculator screen               |

---

## 4. API Contract

### `POST /calculate`

**Request Body:**
```json
{
    "num1": 13,
    "num2": 4,
    "operation": "multiply"
}
```

**Success Response (200):**
```json
{
    "result": 52.0
}
```

**Error Response (400):**
```json
{
    "error": "Division by zero"
}
```

### `GET /`
Returns the calculator HTML page.
