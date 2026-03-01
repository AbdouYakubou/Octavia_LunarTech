# Octavia_LunarTech
This is a repository for the LunarTech AI Internship assessment.

# Overview
Octavia is an AI-powered video translation system that performs:
Speech-to-Text → Translation → Text-to-Speech → Sync → Merge
This project implements a lightweight, reproducible translation quality evaluation pipeline that automatically checks translation output before release.
The goal is to provide a simple, deterministic evaluation step that can be integrated into a CI/CD workflow.

# What This Pipeline Evaluates
The system takes two input files:
source.txt – original source segments
translation.txt – translated output segments
Each line corresponds to one segment.

The pipeline computes:
- Length ratio per segment
- Percentage of segments exceeding a defined length threshold
- Average BLEU score (automatic similarity metric)
- Final PASS / FAIL decision
A structured JSON report is generated, and a clear summary is printed in the terminal.

# Metrics Used in Evaluation
For each segment:
length_ratio = len(translated_segment) / len(source_segment)
This metric is important for synchronization.

In video translation systems, overly long translations can:
- Break subtitle timing
- Cause voiceover overlap
- Disrupt natural pacing

The pipeline computes:
- Average length ratio
- Number of segments exceeding threshold
- Percentage of violations

# BLEU Score
BLEU (Bilingual Evaluation Understudy) is used as a lightweight automatic quality metric.
It measures similarity between a candidate translation and a reference translation.

Why BLEU was chosen:

- No external APIs required
- Fast to compute
- Suitable for CI/CD environments
- Common baseline metric in translation evaluation
In this assignment, the provided translation file is treated as the reference, The BLEU score helps detect semantic degradation.

# Threshold Design
  Thresholds are defined directly in the evaluator constructor:

  TranslationEvaluator(
    max_avg_ratio=1.2,
    max_violation_percent=25,
    min_bleu=0.35
)

# Length Threshold
Average length ratio ≤ 1.2
≤ 25% of segments exceeding 1.2

English → Spanish translations naturally expand due to linguistic structure. A strict 10% violation threshold resulted in false failures for valid translations. Therefore, a 25% tolerance was selected to allow controlled expansion while still preventing synchronization drift.

# BLEU Threshold
BLEU ≥ 0.35

BLEU scores below ~0.35 typically indicate noticeable semantic degradation. The selected threshold ensures acceptable adequacy without being overly restrictive.

# Final Decision Logic
The final putput is:
FINAL DECISION: PASS
which is only PASS if  the;
- Average length ratio is within the limit
- Violation percentage is within liit
- BLUE score meets the minimum threshold
Otherwise:
  FINAL DECISION: FAIL

# Project Structure
octavia-evaluator/
## Project Structure

octavia-evaluator/
├── data/
│ ├── source.txt
│ └── translation.txt
├── evaluator/
│ ├── metrics.py
│ └── evaluator.py
├── report.py
├── config.json
├── main.py
├── requirements.txt
└── Dockerfile

# How to Run
- Build the image:
docker build -t evaluator .
- Run the evaluation:
docker run evaluator

# Local Execution
Install dependencies first:
 pip install -r requirements.txt
then run 
 python main.py

 # Reproducibility
- Python version is fixed via Docker.
- Dependencies are pinned in `requirements.txt`.
- The evaluation pipeline is deterministic.
- No external APIs are required.
