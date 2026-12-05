# Content Consolidation Workbench

Check whether a proposed page merge preserves exact, reviewer-selected facts and caveats. Compare a draft missing a caveat with a corrected draft and a different-intent case.

## Run the fictional example

Requires Python 3. Run from this directory.

```sh
python3 -B demo.py example.json
python3 -B -m unittest -v
```

The example is synthetic. All fixture content and implementation are original. The output supports review of this example and carries no claim about a live market, crawl, or practitioner. The coverage notes and release decision belong to the private work order. [Design reference](https://github.com/tylergargula/merged-content-analysis)

## License

MIT. See [LICENSE](LICENSE).
