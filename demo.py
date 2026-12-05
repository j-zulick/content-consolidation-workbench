"""Deterministic, local replay for the documented fictional example."""

import argparse
import json
from pathlib import Path


def evaluate(data):
    sources = {}
    for source in data["sources"]:
        if not source["id"] or source["id"] in sources:
            raise ValueError("Source IDs must be non-empty and unique")
        sources[source["id"]] = source
    results = []
    for case in data["drafts"]:
        selected = [sources.get(source_id) for source_id in case["source_ids"]]
        intents = {source["intent"] for source in selected if source is not None}
        facts = []
        for required in case["required"]:
            source_id = required["source_id"]
            source = sources.get(source_id)
            quote = required["quote"]
            if not quote.strip() or source is None or source_id not in case["source_ids"]:
                state = "unverified_source"
            elif quote not in source["body"]:
                state = "unverified_source"
            else:
                state = "retained" if quote in case["text"] else "missing_in_draft"
            facts.append({"source_id": source_id, "quote": quote, "state": state})
        if not selected or None in selected or not facts or any(f["state"] == "unverified_source" for f in facts):
            decision = "hold_source_evidence"
        elif intents != {case["intent"]}:
            decision = "keep_separate"
        elif any(f["state"] == "missing_in_draft" for f in facts):
            decision = "revise_missing_fact"
        else:
            decision = "ready_for_review"
        results.append({"id": case["id"], "decision": decision, "facts": facts})
    return {"drafts": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", type=Path)
    options = parser.parse_args()
    try:
        data = json.loads(options.fixture.read_text(encoding="utf-8"))
        result = evaluate(data)
    except (OSError, TypeError, ValueError, KeyError) as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
