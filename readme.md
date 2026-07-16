# Rule-Based Expert System

## Description

This project implements a simple Rule-Based Expert System using the Forward Chaining inference technique.

The system accepts user symptoms as input, applies predefined IF-THEN rules, performs multi-step reasoning, and displays how conclusions are reached.

## Features

- Rule-based knowledge base
- User-defined facts
- Forward Chaining inference
- Multi-step reasoning
- Displays inference steps
- Console-based implementation

## Rules

| Conditions | Conclusion |
|------------|------------|
| Fever + Cough | Flu |
| Flu + Body Pain | High Flu |
| High Flu | Visit Doctor |
| Fever + Rash | Measles |
| Measles | Isolate Patient |

## How to Run

```bash
python main.py
```

## Sample Input

```
fever,cough,body_pain
```

## Sample Output

```
Inference Steps

Rule Fired:
IF ['fever', 'cough']
THEN flu

Rule Fired:
IF ['flu', 'body_pain']
THEN high_flu

Rule Fired:
IF ['high_flu']
THEN visit_doctor

Final Facts

body_pain
cough
fever
flu
high_flu
visit_doctor
```

## Concepts Used

- Expert System
- Knowledge Base
- Rule Engine
- Facts Base
- Forward Chaining
- Artificial Intelligence

## Author

Manthan Deepak Vilankar