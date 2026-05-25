# OpenSpec Calculator

Calculator app done using **Vibe Coding** for the IITM Workshop Spec Driven Software Development.

## VibeCoded using OpenSpec

This calculator was built entirely through vibe coding — no formal specs, no planning docs, just vibes and code.

### Features
- Basic arithmetic: **Add**, **Subtract**, **Multiply**, **Divide**
- Beautiful dark-themed glassmorphism UI
- Keyboard support
- Error handling (division by zero, invalid inputs)

## How to Run

```bash
pip install -r requirements.txt
python app.py
```

- Visit **http://localhost:5000/** to use the calculator UI
- Use `POST /calculate` to call the API programmatically

### API Usage

```bash
curl -X POST http://localhost:5000/calculate \
  -H "Content-Type: application/json" \
  -d '{"num1": 13, "num2": 4, "operation": "multiply"}'
```

**Response:**
```json
{"result": 52.0}
```

### Supported Operations
| Operation  | Value       |
|------------|-------------|
| Addition   | `add`       |
| Subtraction| `subtract`  |
| Multiplication | `multiply` |
| Division   | `divide`    |

## UI

Dark-themed calculator with glassmorphism design, animated background, and color-coded buttons.

## Tech Stack
- **Backend:** Flask (Python)
- **Frontend:** Vanilla HTML, CSS, JavaScript
