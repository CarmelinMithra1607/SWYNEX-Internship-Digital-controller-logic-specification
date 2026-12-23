# VLSI Design Internship – Task 01
## Project: Digital Controller Logic Specification

### 1. About this task
For this task, I worked on a simple digital controller using the practice data provided in the assignment. The aim was to understand how the inputs affect the output, write the logic clearly, and check whether it gives the expected result.

### 2. Files provided for the task
The practice dataset contains 16 records. Each record has these fields:

- `case_id` – identifies each practice case.
- `reset` – reset input.
- `enable` – enable input.
- `input_a` and `input_b` – two logic inputs.
- `expected_output` – output value given in the practice data.

I kept the original files unchanged and saved the working results separately.

### 3. Logic found from the practice data
After checking all 16 records, I found that the output becomes 1 only when reset is 0 and the other three inputs (`enable`, `input_a`, and `input_b`) are all 1. For every other combination, the output is 0.

The Boolean expression is:

`Y = NOT(reset) AND enable AND input_a AND input_b`

This expression was checked against the expected output in all 16 supplied records, and the values matched.

### 4. Truth table
The complete truth table is saved in `truth_table.csv`. It contains all 16 possible combinations of the four inputs.

### 5. Clock and reset assumptions
The assignment asks for clock and reset assumptions but does not give their exact behaviour. So, for this specification, I used the following assumptions:

1. The circuit works on the rising edge of the clock.
2. Reset is active HIGH.
3. Reset is synchronous, which means it is checked at the rising clock edge.
4. When reset is 1, the output is set to 0.
5. Reset is given priority over enable.
6. When reset is 0, the output becomes 1 only if enable, input_a, and input_b are all 1.

These are design assumptions made for this practice task; they are not extra details taken from the input file.

### 6. Validation
I checked three cases as requested in the task:

- **Normal case:** All required inputs are present and the output is calculated as 1.
- **Missing-input case:** `input_b` is left blank in a separate test. The row is rejected and no output is calculated.
- **Constraint case:** `input_a` is given as 2 in a separate test. Since the inputs are binary, the row is rejected and no output is calculated.

The last two cases are synthetic examples added for validation. They are not part of the original practice dataset. The expected and observed results are recorded in `validation_results.csv`, and the program output is saved in `validation_evidence.txt`.

### 7. Steps followed
1. Opened and checked the supplied practice data and data dictionary.
2. Kept copies of the original input files.
3. Compared the input combinations with their expected outputs.
4. Wrote the Boolean expression based on the pattern in the data.
5. Prepared the complete truth table.
6. Ran the normal, missing-input, and invalid-input tests.
7. Saved the results and evidence in separate files.

### 8. How to run the validation
Python 3.8 or later is required. No extra Python packages are needed.

Open a terminal in this folder and run:

`python logic_validation.py`

The final line should show:

`OVERALL: PASS`

### 9. Limitations
This is a simulated practice task and not a real controller used by a client. The assignment does not provide a clock frequency, timing values, or a specific reset type, so the assumptions above are stated clearly. This submission covers the logic specification and its validation; it does not include an HDL design or physical chip layout.
