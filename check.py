"""Validate ITBench-VI JSON Lines and reproduce rubric 1.0."""
import json
import re
import sys
import unicodedata
from datetime import date
from pathlib import Path

WEIGHTS = (25, 20, 15, 10, 10, 10, 10)
ERRORS = set("fact instruction reasoning relevance omission wording safety citation".split())


def require(ok, field):
    if not ok:
        raise ValueError(field)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def score(values):
    require(isinstance(values, list) and len(values) == 7 and
            all(type(n) is int and 1 <= n <= 5 for n in values), "scores")
    return sum(n * w for n, w in zip(values, WEIGHTS)) // 5


def decision(a, b, ca, cb):
    if ca or cb:
        return "neither" if ca and cb else ("B" if ca else "A")
    return "tie" if abs(a - b) < 3 else ("A" if a > b else "B")


def validate(c):
    require(isinstance(c, dict), "record")
    for key in ("id", "prompt", "A", "B", "provenance", "evidence"):
        require(nonempty(c[key]), key)
    require(re.fullmatch(r"IT-[0-9]{3}", c["id"]), "id")
    require(c["A"].strip() != c["B"].strip(), "identical answers")
    require(type(c["revision"]) is int and c["revision"] > 0, "revision")
    require(c["category"] in ("tickets", "support", "python", "translation"), "category")
    require(c["origin"] in ("model", "synthetic"), "origin")
    require(c["status"] in ("draft", "reviewed", "withdrawn"), "status")
    if c["status"] == "reviewed":
        require(nonempty(c["reviewer"]), "reviewer")
        require(date.fromisoformat(c["reviewed_on"]).isoformat() == c["reviewed_on"], "date")
    r = c["reference"]
    for key in ("rationale", "correction"):
        require(nonempty(r[key]), key)
    for key in ("scores", "critical", "errors"):
        require(isinstance(r[key], dict) and set(r[key]) == {"A", "B"}, key)
    for side in "AB":
        flag, errors = r["critical"][side], r["errors"][side]
        require(type(flag) is bool, "critical")
        require(isinstance(errors, list) and set(errors) <= ERRORS and
                len(set(errors)) == len(errors) and (errors or not flag), "errors")
    a, b = [score(r["scores"][side]) for side in "AB"]
    winner = decision(a, b, r["critical"]["A"], r["critical"]["B"])
    require(winner == r["preference"], "preference")
    return a, b, winner


def check(lines):
    ids, prompts, rows = set(), set(), []
    for i, line in enumerate(lines, 1):
        try:
            c = json.loads(line)
            result = validate(c)
            prompt = " ".join(unicodedata.normalize("NFC", c["prompt"]).casefold().split())
            require(c["id"] not in ids, "duplicate id")
            require(prompt not in prompts, "duplicate prompt")
            ids.add(c["id"])
            prompts.add(prompt)
            rows.append((c["id"], *result, c["status"]))
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"line {i}: {exc}") from exc
    require(rows, "empty dataset")
    return rows


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "examples/cases.jsonl"
    try:
        with path.open(encoding="utf-8-sig") as stream:
            records = check(stream)
    except (OSError, ValueError) as err:
        sys.exit(str(err))
    for row in records:
        print(*row)
    print(len(records), "cases |", sum(r[-1] == "reviewed" for r in records), "reviewed")
