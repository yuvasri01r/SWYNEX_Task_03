import pandas as pd
from pathlib import Path

INPUT = Path("practice-data.csv")
OUTPUT = Path("working-output.csv")
TESTS = Path("validation-results.csv")
LOG = Path("evidence-log.txt")

# Documented assumption for this fictional exercise:
# numeric sensor values must be between 0 and 100 inclusive.
MIN_VALUE = 0
MAX_VALUE = 100

def validate_record(row):
    if pd.isna(row["value"]) or str(row["value"]).strip() == "":
        return "REJECTED_MISSING_VALUE"
    try:
        value = float(row["value"])
        threshold = float(row["threshold"])
    except (TypeError, ValueError):
        return "REJECTED_NON_NUMERIC"
    if value < MIN_VALUE or value > MAX_VALUE:
        return "REJECTED_OUT_OF_RANGE"
    return "ALERT" if value >= threshold else "NORMAL"

def main():
    data = pd.read_csv(INPUT)
    required = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]
    missing_cols = [c for c in required if c not in data.columns]
    if missing_cols:
        raise ValueError(f"Missing required columns: {missing_cols}")

    data["test_result"] = data.apply(validate_record, axis=1)
    data.to_csv(OUTPUT, index=False)

    cases = [
        ("T01", "Normal input", 42, 60, "NORMAL"),
        ("T02", "Missing value", None, 60, "REJECTED_MISSING_VALUE"),
        ("T03", "Out-of-range value", 120, 60, "REJECTED_OUT_OF_RANGE"),
    ]
    rows = []
    for test_id, name, value, threshold, expected in cases:
        test_row = pd.Series({"value": value, "threshold": threshold})
        observed = validate_record(test_row)
        rows.append({
            "test_id": test_id,
            "test_case": name,
            "expected": expected,
            "observed": observed,
            "pass_fail": "PASS" if observed == expected else "FAIL",
            "evidence": f"{name}: expected={expected}; observed={observed}"
        })
    pd.DataFrame(rows).to_csv(TESTS, index=False)

    counts = data["test_result"].value_counts().to_dict()
    with LOG.open("w", encoding="utf-8") as f:
        f.write("SWYNEX TASK 03 - SENSOR LOGIC VALIDATION EVIDENCE\\n")
        f.write("Input: practice-data.csv (supplied synthetic practice data)\\n")
        f.write(f"Records processed: {len(data)}\\n")
        f.write("Range assumption: 0 <= value <= 100 (inclusive)\\n")
        f.write("Threshold rule: value >= threshold => ALERT; otherwise NORMAL\\n\\n")
        for _, r in pd.DataFrame(rows).iterrows():
            f.write(f'{r["test_id"]} | {r["test_case"]} | expected={r["expected"]} | observed={r["observed"]} | {r["pass_fail"]}\\n')
        f.write("\\nBaseline output counts:\\n")
        for key, value in counts.items():
            f.write(f"{key}: {value}\\n")
        f.write("\\nNote: Synthetic edge cases are created inside the test script; supplied practice-data.csv is not modified.\\n")

    print("TASK 03 VALIDATION SUCCESSFUL")
    print(f"Records processed: {len(data)}")
    print(f"Output saved: {OUTPUT}")
    print(f"Test results saved: {TESTS}")
    print(f"Evidence log saved: {LOG}")
    print("Validation cases: 3; all expected results checked.")

if __name__ == "__main__":
    main()
