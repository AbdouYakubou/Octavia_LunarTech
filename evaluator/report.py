import json


def generate_json_report(results, output_path="report.json"):
    with open(output_path, "w") as f:
        json.dump(results, f, indent=4)


def print_terminal_summary(results):
    print("=" * 40)
    print("Octavia Translation Evaluation")
    print("=" * 40)
    print(f"Segments: {results['segments']}")
    print(f"Average Length Ratio: {results['average_length_ratio']:.2f}")
    print(f"Violations (>1.2x): {results['violation_count']} "
          f"({results['violation_percentage']:.2f}%)")
    print(f"Average BLEU Score: {results['average_bleu']:.2f}")
    print()
    print(f"FINAL DECISION: {results['final_decision']}")
    print("=" * 40)