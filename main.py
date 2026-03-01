import argparse

from evaluator.evaluator import TranslationEvaluator
from evaluator.report import generate_json_report, print_terminal_summary


def load_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f.readlines()]


def main():
    

    parser = argparse.ArgumentParser()
    parser.add_argument("--source", default="data/source.txt")
    parser.add_argument("--translation", default="data/translation.txt")

    args = parser.parse_args()

    source_segments = load_file(args.source)
    translated_segments = load_file(args.translation)

    evaluator = TranslationEvaluator()

    results = evaluator.evaluate(source_segments, translated_segments)

    generate_json_report(results)
    print_terminal_summary(results)


if __name__ == "__main__":
    main()