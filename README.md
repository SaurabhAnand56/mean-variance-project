# Mean-Variance-Standard Deviation Calculator (freeCodeCamp)

This is a small Python project based on the freeCodeCamp "Mean-Variance-Standard Deviation Calculator" challenge.

## Project files

- `mean_var_std.py`: contains `calculate(data)` that:
  - validates input length is 9 numbers
  - reshapes into 3x3 NumPy array
  - returns dictionary with:
    - `mean`, `variance`, `standard deviation`, `max`, `min`, `sum` (axis 0, axis 1, flattened)
- `main.py`: sample usage script
- `test_module.py`: unittest file
- `requirements.txt`: project requirements

## Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run main demo:

```bash
python main.py
```

3. Run tests:

```bash
python test_module.py
```

## Output example

`python main.py` prints a dictionary with computed values for `[0,1,2,3,4,5,6,7,8]`.
