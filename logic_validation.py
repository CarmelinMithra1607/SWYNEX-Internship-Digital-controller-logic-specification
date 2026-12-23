"""
VLSI Task 01 - Specify Logic
Logic: Y = NOT reset AND enable AND input_a AND input_b
Run: python logic_validation.py
"""
import csv

def evaluate(row):
    required = ["reset", "enable", "input_a", "input_b"]
    for field in required:
        if field not in row or row[field] is None or str(row[field]).strip() == "":
            raise ValueError(f"missing {field}")
    values = {}
    for field in required:
        try:
            values[field] = int(row[field])
        except (TypeError, ValueError):
            raise ValueError(f"{field} must be 0 or 1")
        if values[field] not in (0, 1):
            raise ValueError(f"{field}={values[field]} is outside binary range")
    return int(
        values["reset"] == 0
        and values["enable"] == 1
        and values["input_a"] == 1
        and values["input_b"] == 1
    )

def main():
    cases = [
        ("V01 normal", {"reset": 0, "enable": 1, "input_a": 1, "input_b": 1}, "output=1"),
        ("V02 missing", {"reset": 0, "enable": 1, "input_a": 1, "input_b": ""}, "reject: missing input_b"),
        ("V03 constraint", {"reset": 0, "enable": 1, "input_a": 2, "input_b": 1}, "reject: input_a=2 is outside binary range"),
    ]
    all_passed = True
    for name, row, expected in cases:
        try:
            result = f"output={evaluate(row)}"
        except ValueError as exc:
            result = f"reject: {exc}"
        passed = result == expected
        all_passed = all_passed and passed
        print(f"{name}: expected [{expected}] | observed [{result}] | {'PASS' if passed else 'FAIL'}")
    print("OVERALL:", "PASS" if all_passed else "FAIL")

if __name__ == "__main__":
    main()
