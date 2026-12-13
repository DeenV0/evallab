# EvalLab

A Python CLI for auditing paired Vietnamese technical answer reviews. It checks record structure, unique prompts, numerical scores, critical flags and the final preference. A human reviewer still decides whether the content is accurate.

## Run from this folder (Python 3.10+, standard library)

    python check.py
    python check.py examples/cases.jsonl
    python -m unittest -v

The fictional draft example prints IT-001 100 71 A draft. It is a scoring example, not a measurement of any AI service. Copy the JSONL record to build your own dataset. Use one UTF-8 JSON object per line with a unique IT- plus three digit ID. Valid categories are tickets, support, python and translation. Use origin synthetic or model, with provenance and evidence. A reviewed case requires reviewer and reviewed_on (YYYY-MM-DD).

## Review method

Score accuracy, instruction following, reasoning, relevance, completeness, clarity and safety from 1 to 5. Their weights are 25, 20, 15, 10, 10, 10 and 10 percent. Divide the weighted sum by 5. If both answers have critical errors, return neither. Otherwise exclude the critical side. With no flags, a gap below 3 points means a tie. See EVALUATION_RUBRIC.md for the Vietnamese guide.

The checker stops at the first invalid record. Keep client information out of public data. Only publish reviews you have verified.
