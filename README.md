# SWYNEX Embedded Systems Internship - Task 03

## Test Sensor Logic

### Objective

Test missing sensor samples and out-of-range values using the supplied fictional practice data.

### Files

* `practice-data.csv` - supplied original input (24 records, 6 fields).
* `data-dictionary.csv` - supplied field descriptions and units/meaning.
* `run\_task3.py` - reproducible Python validation script.
* `working-output.csv` - generated baseline output with a `test\_result` column.
* `validation-results.csv` - three test cases with expected, observed, pass/fail and evidence.
* `evidence-log.txt` - plain-text execution and validation evidence.
* `validation-template-original.csv` - untouched copy of the supplied template.

### Setup and execution

1. Install Python 3 and pandas (`py -m pip install pandas` on Windows).
2. Open this folder in VS Code or PowerShell.
3. Run `py run\_task3.py`.
4. Confirm that `working-output.csv`, `validation-results.csv`, and `evidence-log.txt` are created.

### Validation logic and assumptions

* Required fields are `sample\_id`, `timestamp`, `sensor`, `value`, `threshold`, and `status`.
* `value` must be numeric and within 0 to 100 inclusive. This is a clearly documented synthetic constraint for this exercise; the supplied dictionary does not define sensor-specific physical ranges.
* Missing values are rejected and are not silently replaced.
* For valid values, `value >= threshold` produces `ALERT`; otherwise the result is `NORMAL`.
* Synthetic edge cases are created in the script for a normal input, missing value, and out-of-range value. The original practice input remains unchanged.

### Limitations

This is a local simulation using fictional practice data, not a real sensor connection. The 0-100 range is an exercise assumption, not a manufacturer specification. Sensor-specific units and calibrated limits were not supplied.

### &#x20;Evidence

The evidence folder contains screenshots demonstrating:



1\. Successful execution of the Task 3 Python validation script.

2\. Generated output files.

3\. Validation results showing all three test cases passed.



The execution details are also recorded in `evidence-log.txt`.

