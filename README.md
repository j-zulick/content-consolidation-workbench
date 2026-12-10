# Content Consolidation Workbench

Check whether a proposed page merge preserves exact, reviewer-selected facts and caveats. Compare a draft missing a caveat with a corrected draft and a different-intent case.

## Run the fictional example

Requires Python 3. Run from this directory.

```sh
python3 -B demo.py example.json
python3 -B -m unittest -v
```

## Reading the output

Each draft gets one decision. Each required fact shows its `source_id`, its exact `quote` (the passage), a `state` and a plain `why`.

| Decision | Meaning | In the example |
| --- | --- | --- |
| `revise_missing_fact` | A required quote is in its source but not in the draft. | `missing-caveat` drops the same-axle brake pad caveat from `install`. |
| `ready_for_review` | Every required quote appears in the draft and all selected sources share the draft's intent. | `corrected` restores the exact same-axle sentence. |
| `keep_separate` | The selected sources have more than one intent, so the pages should not be merged. | `mixed-intent` combines an `install` page with a `buy` page. The output does not name the conflicting intent. Compare `intent` in `example.json`. |
| `hold_source_evidence` | A selected or required source is missing, unselected, or does not contain the quote, or the quote is empty. | `missing-source` cites `other`, which does not exist. |

Checks run in that order of precedence: hold, then keep separate, then revise, then ready.

Matching is exact text: a quote counts only if the same characters appear in the source and in the draft. A paraphrase or a one-character change counts as missing. A negated sentence that still contains the quote counts as retained, so a reviewer should read the sentence around it.

`ready_for_review` is not approval. An editor still approves the merge. Retiring URLs or generating redirects stays gated on an approved mapping in Redirect Launch Gate.

The example is synthetic. All fixture content and implementation are original. The output supports review of this example and carries no claim about a live market, crawl, or practitioner. The coverage notes and release decision belong to the private work order. [Design reference](https://github.com/tylergargula/merged-content-analysis)

## License

MIT. See [LICENSE](LICENSE).
