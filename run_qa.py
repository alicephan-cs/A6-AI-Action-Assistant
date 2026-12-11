import json
import csv
import time
from pathlib import Path

from extractor import extract_tasks

cases = json.loads(
    Path("tests/qa_cases.json").read_text()
)

results = []

for case in cases:
    print("\n" + "=" * 60, flush=True)
    print(case["id"], "-", case["scenario"], flush=True)
    print("Message:", case["message"], flush=True)
    print("Expected:", case["expected"], flush=True)

    start = time.perf_counter()

    try:
        actual = extract_tasks(case["message"])
        error = ""

    except Exception as exc:
        actual = None
        error = str(exc)

    duration = round(time.perf_counter() - start, 2)

    print(
        "Actual:",
        json.dumps(actual, indent=2),
        flush=True
    )

    if error:
        print("Error:", error, flush=True)

    print("Duration:", duration, "seconds", flush=True)

    results.append({
        "id": case["id"],
        "scenario": case["scenario"],
        "message": case["message"],
        "expected": case["expected"],
        "actual": json.dumps(actual),
        "duration_seconds": duration,
        "error": error,
        "result": "",
        "observations": ""
    })

output = Path("documentation/qa_results.csv")

with output.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=list(results[0].keys())
    )

    writer.writeheader()
    writer.writerows(results)

print("\nEvaluation completed.")
print("Total test cases:", len(results))
print("Results saved to:", output)
