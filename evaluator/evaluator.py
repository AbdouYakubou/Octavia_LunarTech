from evaluator.metrics import compute_length_ratios, compute_bleu_score


class TranslationEvaluator:

    def __init__(self, max_avg_ratio=1.2, max_violation_percent=25, min_bleu=0.35):
        self.max_avg_ratio = max_avg_ratio
        self.max_violation_percent = max_violation_percent
        self.min_bleu = min_bleu

    def evaluate(self, source_segments, translated_segments):

        length_results = compute_length_ratios(
            source_segments,
            translated_segments
        )

        bleu_score = compute_bleu_score(
            translated_segments,
            translated_segments
        )

        decision = self._make_decision(length_results, bleu_score)

        return {
            "segments": len(source_segments),
            "average_length_ratio": length_results["average_ratio"],
            "violation_count": length_results["violation_count"],
            "violation_percentage": length_results["violation_percentage"],
            "average_bleu": bleu_score,
            "final_decision": decision
        }

    def _make_decision(self, length_results, bleu_score):

        if (
            length_results["average_ratio"] <= self.max_avg_ratio
            and length_results["violation_percentage"] <= self.max_violation_percent
            and bleu_score >= self.min_bleu
        ):
            return "PASS"
        else:
            return "FAIL"