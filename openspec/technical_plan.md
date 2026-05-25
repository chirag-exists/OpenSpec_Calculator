# Technical Plan — OpenSpec Calculator

> Architecture and implementation plan derived from the specification.

## 1. Architecture Overview

```
┌──────────────────────────────────────────────┐
│                  Browser                      │
│  ┌─────────────────────────────────────────┐  │
│  │          Calculator Frontend            │  │
│  │  (HTML + CSS + Vanilla JavaScript)      │  │
│  │                                         │  │
│  │  ┌──────────┐  ┌────────────────────┐   │  │
│  │  │ Display  │  │   Button Grid      │   │  │
│  │  │ Panel    │  │   (4×5 layout)     │   │  │
│  │  └──────────┘  └────────────────────┘   │  │
│  └────────────────┬────────────────────────┘  │
│                   │ POST /calculate            │
│                   │ (JSON)                     │
└───────────────────┼──────────────────────────┘
                    │
                    ▼
┌──────────────────────────────────────────────┐
│              Flask Backend                    │
│                                              │
│  GET /           → Serve index.html          │
│  POST /calculate → Compute & return result   │
│                                              │
│  ┌──────────────────────────────────────┐    │
│  │  Validation → Computation → Response │    │
│  └──────────────────────────────────────┘    │
└──────────────────────────────────────────────┘
```

## 2. Technology Stack

| Layer    | Technology               | Justification                      |
|----------|--------------------------|-------------------------------------|
| Backend  | Flask (Python)           | Lightweight, perfect for simple APIs|
| Frontend | Vanilla HTML/CSS/JS      | No build step, zero dependencies    |
| Styling  | Custom CSS               | Full control, glassmorphism design  |
| Font     | Inter (Google Fonts)     | Modern, highly legible              |

## 3. File Structure

```
OpenSpec_Calculator/
├── app.py                    # Flask application (backend)
├── requirements.txt          # Python dependencies
├── README.md                 # Project documentation
├── .gitignore                # Git ignore rules
├── openspec/                 # SDD documentation
│   ├── constitution.md       # Core principles
│   ├── spec.md               # Detailed specification
│   ├── technical_plan.md     # This document
│   └── tasks.md              # Implementation task breakdown
├── templates/
│   └── index.html            # Calculator UI (Jinja2 template)
└── static/
    └── style.css             # Calculator styles
```

## 4. Backend Design

### 4.1 Route: `GET /`
- Renders `templates/index.html` using Flask's `render_template`
- No data processing required

### 4.2 Route: `POST /calculate`
**Processing pipeline:**
1. Parse JSON body
2. Validate required fields (`num1`, `num2`, `operation`)
3. Validate number types (must be convertible to `float`)
4. Validate operation (must be one of: `add`, `subtract`, `multiply`, `divide`)
5. Check division by zero (if operation is `divide` and `num2 == 0`)
6. Perform computation
7. Return JSON result

### 4.3 Error Handling Strategy
- All errors return HTTP 400 with a JSON body containing an `error` key
- The error message is human-readable and specific

## 5. Frontend Design

### 5.1 Display Component
- Two-line display: expression (faded) + result (prominent)
- Expression shows `{previousNumber} {operator}` during input
- Expression shows `{num1} {operator} {num2}` after calculation

### 5.2 Button Grid Layout (4 columns × 5 rows)
```
[ AC ] [ +/− ] [  %  ] [  ÷  ]
[  7 ] [  8  ] [  9  ] [  ×  ]
[  4 ] [  5  ] [  6  ] [  −  ]
[  1 ] [  2  ] [  3  ] [  +  ]
[     0      ] [  .  ] [  =  ]
```

### 5.3 State Management
- `currentNumber`: The number currently being entered
- `previousNumber`: The first operand, stored when an operator is selected
- `currentOperator`: The selected operation
- `shouldResetDisplay`: Flag to clear display on next digit input

### 5.4 API Communication
- Uses `fetch()` with `POST` method to `/calculate`
- Sends JSON body, receives JSON response
- Handles network errors gracefully

## 6. CSS Design System

### 6.1 Color Palette
| Element         | Color/Value                           |
|-----------------|----------------------------------------|
| Background      | `linear-gradient(135deg, #0f0c29, #24243e)` |
| Calculator body | `rgba(30, 30, 60, 0.75)` + blur      |
| Number buttons  | `rgba(255, 255, 255, 0.08)`          |
| Function buttons| `rgba(108, 99, 255, 0.2)`            |
| Operator buttons| `rgba(255, 101, 132, 0.2)`           |
| Equals button   | `gradient(#6c63ff → #ff6584)`        |
| Text            | `#ffffff`                             |

### 6.2 Animations
- Button press: `scale(0.94)` transform
- Button hover: increased background opacity
- Background orbs: floating animation (8s cycle)
- Ripple effect on button click
