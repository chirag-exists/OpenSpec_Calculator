# Completed Tasks Checklist

## Phase 1: Environment & Scaffolding
- [x] Create project layout and ignore rules
- [x] Configure dependencies in requirements.txt
- [x] Implement backend Flask skeleton at `app.py`

## Phase 2: Backend Core & API
- [x] Implement supported operations list (add, subtract, multiply, divide)
- [x] Implement API payload validators (field checks, float cast, operation check)
- [x] Implement safe division handling (return 400 for division by zero)
- [x] Secure API responses and error messages

## Phase 3: Frontend Calculator UI
- [x] Create layout skeleton inside `templates/index.html`
- [x] Implement display lines (expression history + current result)
- [x] Implement 4x5 layout button grid with semantic button types
- [x] Build vanilla CSS stylesheet with high-fidelity glassmorphism dark-theme
- [x] Add float keyframe animations and button presses
- [x] Implement JS state controllers (numbers, decimals, operators, negate, clear)
- [x] Connect JS to `/calculate` POST endpoint via asynchronous fetches
- [x] Set up keydown keyboard listener mappings
