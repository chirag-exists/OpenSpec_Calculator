# OpenSpec Calculator

Calculator app built using **Spec-Driven Development (SDD)** for the IITM Workshop Spec Driven Software Development.

## OpenSpec

This project was built following the [OpenSpec](https://github.com/Fission-AI/OpenSpec) Spec-Driven Development methodology. Every line of code traces back to a formal specification document.

### SDD Documents

| Document | Purpose |
|----------|---------|
| [Constitution](openspec/constitution.md) | Core principles and rules governing development |
| [Specification](openspec/spec.md) | Detailed functional & non-functional requirements |
| [Technical Plan](openspec/technical_plan.md) | Architecture, file structure, and design system |
| [Tasks](openspec/tasks.md) | Step-by-step implementation task breakdown |

### SDD Workflow Used

1. **Constitution** → Established the core principles (simplicity, correctness, separation of concerns)
2. **Specification** → Defined every feature, edge case, and API contract
3. **Technical Plan** → Designed the architecture and component breakdown
4. **Task Breakdown** → Converted the plan into actionable implementation steps
5. **Implementation** → Built the code following the specs exactly

## Features

- ✅ Basic arithmetic: **Add**, **Subtract**, **Multiply**, **Divide**
- ✅ Beautiful dark-themed glassmorphism UI
- ✅ Full keyboard support
- ✅ Error handling (division by zero, invalid inputs)
- ✅ Operation chaining
- ✅ Percentage & sign toggle
- ✅ Mobile responsive

## How to Run

```bash
pip install -r requirements.txt
python app.py
```

- Visit **http://localhost:5000/** to access the calculator UI with buttons and instant results.
- Use `POST /calculate` to call the calculator API programmatically.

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

| Operation      | API Value    | Symbol |
|----------------|-------------|--------|
| Addition       | `add`       | +      |
| Subtraction    | `subtract`  | −      |
| Multiplication | `multiply`  | ×      |
| Division       | `divide`    | ÷      |

## Tech Stack

- **Backend:** Flask (Python)
- **Frontend:** Vanilla HTML, CSS, JavaScript
- **Methodology:** OpenSpec SDD
