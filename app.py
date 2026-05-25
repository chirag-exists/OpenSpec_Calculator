"""
OpenSpec Calculator — Flask Backend
====================================
Spec-Driven Development (SDD) implementation.

This module implements the calculator API as defined in:
  - openspec/spec.md (Section 4: API Contract)
  - openspec/technical_plan.md (Section 4: Backend Design)

Routes:
  GET  /           → Serves the calculator HTML page
  POST /calculate  → Performs arithmetic and returns JSON result

Constitution Reference:
  - Principle 2: Correctness Above All
  - Principle 3: Clean Separation of Concerns
  - Principle 4: Error Transparency
"""

from flask import Flask, request, jsonify, render_template

# ---------------------------------------------------------------------------
# Application Setup
# ---------------------------------------------------------------------------
app = Flask(__name__)


# ---------------------------------------------------------------------------
# Supported Operations
# Maps operation string identifiers to lambda functions.
# Spec Reference: spec.md Section 1.1 (Operations Table)
# ---------------------------------------------------------------------------
OPERATIONS = {
    'add':      lambda a, b: a + b,
    'subtract': lambda a, b: a - b,
    'multiply': lambda a, b: a * b,
    'divide':   lambda a, b: a / b,
}


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.route('/')
def index():
    """
    Serve the calculator UI.

    Technical Plan Reference: Section 4.1 (Route: GET /)
    """
    return render_template('index.html')


@app.route('/calculate', methods=['POST'])
def calculate():
    """
    Perform an arithmetic calculation.

    Expects JSON body:
        {
            "num1": <number>,
            "num2": <number>,
            "operation": "add" | "subtract" | "multiply" | "divide"
        }

    Returns JSON:
        Success → { "result": <number> }
        Error   → { "error": "<message>" }

    Processing Pipeline (Technical Plan Section 4.2):
        1. Parse JSON body
        2. Validate required fields
        3. Validate number types
        4. Validate operation identifier
        5. Check division by zero
        6. Perform computation
        7. Return JSON result

    Error Handling (Spec Section 3):
        All errors return HTTP 400 with a descriptive JSON error message.
    """
    data = request.get_json()

    # Step 1-2: Validate required fields
    num1 = data.get('num1')
    num2 = data.get('num2')
    operation = data.get('operation')

    if num1 is None or num2 is None or operation is None:
        return jsonify({'error': 'Missing required fields'}), 400

    # Step 3: Validate number format
    try:
        num1 = float(num1)
        num2 = float(num2)
    except (ValueError, TypeError):
        return jsonify({'error': 'Invalid number format'}), 400

    # Step 4: Validate operation
    if operation not in OPERATIONS:
        return jsonify({'error': 'Invalid operation'}), 400

    # Step 5: Check division by zero
    if operation == 'divide' and num2 == 0:
        return jsonify({'error': 'Division by zero'}), 400

    # Step 6: Perform computation
    result = OPERATIONS[operation](num1, num2)

    # Step 7: Return result
    return jsonify({'result': result})


# ---------------------------------------------------------------------------
# Entry Point
# ---------------------------------------------------------------------------
if __name__ == '__main__':
    app.run(debug=True, port=5000)
