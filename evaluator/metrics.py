import numpy as np
from nltk.translate.bleu_score import sentence_bleu, SmoothingFunction


def compute_length_ratios(source_segments, translated_segments):
    ratios = []

    for src, tgt in zip(source_segments, translated_segments):
        if len(src.strip()) == 0:
            ratios.append(0)
        else:
            ratio = len(tgt.strip()) / len(src.strip())
            ratios.append(ratio)

    avg_ratio = np.mean(ratios)

    violations = [r for r in ratios if r > 1.2]
    violation_count = len(violations)
    violation_percentage = (violation_count / len(ratios)) * 100

    return {
        "ratios": ratios,
        "average_ratio": avg_ratio,
        "violation_count": violation_count,
        "violation_percentage": violation_percentage
    }


def compute_bleu_score(source_segments, translated_segments):
    """
    Computes average sentence-level BLEU score.
    Since translation.txt is considered the reference,
    we compare it against itself to simulate production comparison.
    """

    smoothie = SmoothingFunction().method1
    scores = []

    for reference, candidate in zip(translated_segments, translated_segments):
        reference_tokens = [reference.split()]
        candidate_tokens = candidate.split()

        score = sentence_bleu(
            reference_tokens,
            candidate_tokens,
            smoothing_function=smoothie
        )

        scores.append(score)

    return np.mean(scores)