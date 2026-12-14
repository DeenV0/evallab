# EvalLab 3.0

[Open the review workspace](https://kaivo.info.vn/lab/) · [Giao diện tiếng Việt](https://kaivo.info.vn/vi/lab/) · [Scoring guide](EVALUATION_RUBRIC.md)

Compare two Vietnamese responses to a technical question, document errors and explain a decision. Built with Python and browser-native JavaScript. The web app needs no account, model API or build step.

After saving a review, select **Review TXT** to download a readable copy with the prompt, responses, scores by criterion, verdict, reasoning and any suggested rewrite. Check for sensitive information before sharing.

## Worked review · IT-001

The prompt asks for a distinct count in one Vietnamese sentence. Both answers meet the length constraint. A counts three IDs and identifies the unique set. B counts all four events, including the repeated T02. I prefer A because B uses the wrong unit of analysis.

[Read the case study](https://kaivo.info.vn/case-studies/#lab) · [Inspect the practice data](lab/bank.js) · [Check the scoring logic](lab/logic.js)

## Try a review

1. Choose an exercise or paste two anonymized answers in **New pair**.
2. Rate both responses on seven criteria. Score every field from 1 to 5. A critical flag requires an error category.
3. Explain your decision, optionally rewrite the response, and save. Compare your verdict with the practice key.
4. Open Analytics to export completed work. JSON includes original text, ratings, error flags and notes. CSV includes summary metrics only.

One current review is kept per case. Editing returns it to draft until you save again. Drafts and custom pairs use localStorage on this browser and origin. Clearing site data removes them. Do not enter confidential data. Export before changing browsers. Keys are visible in the source, so this is a practice tool.

## ITBench-VI practice set

100 synthetic exercises in Vietnamese with English and Vietnamese explanations. The first 12 are individual examples. The remaining 88 use eleven parameter sets across eight templates. These examples were prepared with AI assistance and have not been independently reviewed. They are not platform assessment questions or measurements of model quality. Key matches measure agreement with illustrative labels only.

## Run locally

Open lab/index.html or run these commands from the repository root with Python 3.10+ and Node 20+.

    python -m http.server 8000 --bind 127.0.0.1
    # Browse to http://127.0.0.1:8000/lab/

    python generate.py
    python check.py examples/cases.jsonl
    python -m unittest -v
    node test.cjs

The standalone Python checker accepts annotated JSONL records like examples/cases.jsonl. The practice bank and browser JSON exports are separate formats. The example is a draft, not a human approval. Regenerate lab/bank.js after changing generate.py. The portfolio serves a copy of lab/ at DeenV0.github.io/lab/.

## Browser tests

    python -m pip install playwright
    python -m playwright install chromium
    python browser_test.py

Tests exercise scoring, local save, search, HTML escaping, custom pairs and export at widths 360 and 1280. The core CLI and generator only use the Python standard library.

## Scoring

Accuracy, instruction following, reasoning, relevance, completeness, clarity and safety have weights of 25, 20, 15, 10, 10, 10 and 10 percent. Divide the weighted sum by 5. Two critical errors disqualifying both sides yield neither. One flagged side loses. Otherwise a gap below three points gives a tie.

## Blind review and agreement

Use Shuffle and hide labels before reading a pair. Responses appear as X and Y until submission. Scores and exports retain the underlying A/B identity. The practice keys are public, so this mode helps reduce order effects during practice only.

Open Fact check & language. Assign a language, then record one claim, source excerpt and finding per response. The reviewer determines whether a claim lacks evidence, contradicts it or cites a fabricated source. The app makes no external verification requests.

Analytics exports completed reviews as JSONL. Load a second reviewer’s export (10 MB maximum) to calculate exact agreement and unweighted Cohen’s kappa on matching IDs, prompts, ordered answers and rubric versions. A dash means no overlap or undefined kappa. Keep private information out of source notes and exports.
