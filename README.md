# CS311 — Naive vs KMP Pattern Matching

Educational Python implementation inspired by **On the Practical Power of Automata in Pattern Matching** (2024). It compares naive search with the Knuth–Morris–Pratt (KMP) automaton approach for exact matching and parameterized matching (consistent one-to-one renaming of symbols).

## Research reference

Ora Amir, Amihood Amir, Aviezri Fraenkel and David Sarne. *On the Practical Power of Automata in Pattern Matching*. SN Computer Science 5, 400 (2024). DOI: [10.1007/s42979-024-02679-7](https://doi.org/10.1007/s42979-024-02679-7).

## Run

Requires Python 3.8+; no external packages. From the project directory:

```bash
python main.py
python -m unittest -v
python benchmark.py
```

Choose `1` for built-in examples or `2` to supply a text and pattern. All match positions are zero-based. Overlapping matches are included. By convention, an empty pattern matches every boundary (including the end of the text).

## Files and algorithms

- `algorithms.py`: four search functions plus failure-link and previous-occurrence helpers.
- `main.py`: interactive console demo and elapsed-time comparison.
- `test_algorithms.py`: known examples, edge cases, exhaustive small binary inputs and seeded random cross-checks.
- `benchmark.py`: reproducible small random and structured-text experiments.
- `sample_outputs.txt`: actual example outputs and one benchmark run from the development environment.

| Method | Idea | Time (worst case for exact, expected hash-table operations for parameterized) |
|---|---|---|
| Naive exact | Try each possible start; stop at first mismatch | O(nm) |
| KMP exact | Use the LPS table to avoid restarting the text scan | O(n+m) |
| Naive parameterized | Use two dictionaries for a bijection at each start | O(nm) expected upper bound |
| KMP parameterized | Encode previous-occurrence distances and use parameterized failure links | O(n+m) expected |

`n` = text length; `m` = pattern length. Time bounds assume a nonempty pattern. Exact KMP uses O(m) auxiliary space, excluding returned matches. This parameterized KMP implementation precomputes the text distances and therefore uses O(n+m) auxiliary space. The paper describes a balanced-tree approach with O((n+m) log sigma) time for sigma = min(m, alphabet size) (with the logarithmic factor treated as at least one); the Python dictionary variant relies on average constant-time dictionary operations rather than guaranteeing that bound.

### Example

Text: `ABABAC`; pattern: `ABAC`. Both exact algorithms return `[2]`. The exact LPS table is `[0, 0, 1, 0]`.

Text: `XYXY`; pattern: `ABAB`. Both exact algorithms return `[]`, and both parameterized algorithms return `[0]` because A maps to X and B maps to Y.

### Previous occurrences and failure links

For `ABAB`, the previous-distance encoding is `[0, 0, 2, 2]`. Zero means no previous occurrence. A first occurrence in a pattern can match a source symbol with no previous occurrence in the current window (distance zero or greater than the number of matched symbols). A repeated pattern symbol must match the same distance. The same rule builds the parameterized failure links and performs the search.

## Experiment scope and limitations

The paper uses C++ algorithms, million-symbol random strings, multiple alphabet sizes and pattern lengths, ten trials per setting, and DNA and grayscale-image case studies. This is a simplified Python experiment: 20,000-symbol random texts, two alphabet sizes, 64-symbol patterns, five planted copies, five trials, and one structured worst-case example. No DNA or image experiments are reproduced. Parameterized naive search uses a direct forward/reverse mapping rather than the paper's comparison routine, while the parameterized KMP uses previous-distance arrays instead of balanced trees. Timing includes preprocessing and match-list construction, and varies by machine and implementation. The paper's reported speed ratios need not be reproduced. Correctness and runtime are separate concerns.

The original presentation proposed exact matching only; this educational code extends that scope to parameterized matching to illustrate the paper's central result. The student must review the implementation, verify it personally, acknowledge assistance used, and confirm the final scope with the instructor as needed.

## Acknowledgment

The research paper is the algorithmic reference. This educational Python reference and explanatory documentation were prepared with AI assistance; the student should review, adapt and test them independently and disclose assistance in accordance with course requirements. No original C++ implementation was copied.
