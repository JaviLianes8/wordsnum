# wordsnum 1.0.0 certification report

Candidate: `1567cb5fc493b62dd57f6efbf29896c061e862fc`. Runtime source and tests match `2d4230d3f4d681e9cdc4251bd9d6f2ea62ad1824`; the sole subsequent change is the changelog note recording the closed stdout pipe exit status. Published baseline: `0.2.0`.
Neither distribution contains this report.

## Final scorecard

| Item | Result | Evidence |
| --- | --- | --- |
| 1 | PASS | Public signatures and defaults checked against the 0.2.0 package; documented changes are in the changelog. |
| 2 | PASS | The exact eleven exports and all four `Kind` values are pinned in `tests/test_contract.py`. |
| 3 | PASS | API docstrings are exercised by the doctest contract; the guide's typed example runs in `tests/test_cert_regressions.py`. |
| 4 | PASS | Strict type checking of source and tests; installed `py.typed` checked as a package resource. |
| 5 | PASS | Error subclasses and original spans remain available without exposing input in diagnostic text. Tests include 11,000-character input and closed output pipes. |
| 6 | PASS | `tests/test_contract.py` pins exact values, result metadata, signatures, exception hierarchy and CLI entry point. |
| 7 | PASS | Windows ICU 72.1 en_US spellout oracle, 1,613 cardinals: -100 through 1,000 plus 512 seeded below 10^12. Only discretionary soft hyphens and zero-width spaces were removed from ICU output. Other forms are covered by a separately implemented test oracle and labeled grammar cases. |
| 8 | PASS | Three installed CLI tests passed in a clean venv. The published 0.2.0 wheel was downloaded from PyPI, verified against its SHA-256, installed, and upgraded in place to the candidate. Version, exports, API and CLI worked before and after; pip check reported no broken requirements. |
| 9 | PASS | Seeded grammar and round trips; 600 finder differential cases; adversarial repeated words and long numeric tokens; Python limit 640 exercised without changing process settings. |
| 10 | PASS | Eight native Windows interpreters and Ubuntu 3.14.4, with source and installed-wheel results recorded separately. |
| 11 | PASS | PyPI README uses absolute repository links; twine check --strict passed both exact R14 artifacts. |
| 12 | PASS | Dated 1.0.0 changelog: stable API, longest-prefix matching, private diagnostics, bounded decimal conversion and quiet stdout close. |
| 13 | PASS | Stable metadata, Python >=3.10, MIT, zero dependencies, version and Source/Issues/Changelog URLs. |
| 14 | PASS | Wheel: 17 entries; source distribution: 19. Both include LICENSE and py.typed; no tests, scripts or scratch files. The rebuilt R14 wheel is byte-for-byte identical to R13, and only CHANGELOG.md changed in the fully compared archive members of the sdist. Artifact hashes follow below. |
| 15 | PASS | Ruff format: 33 files; Ruff lint: clean; strict mypy: 25 source and test files. On R13, Python 3.14.6 passed 337 tests in 29.34 s, including the three installed CLI tests. Runtime and test inputs are identical at R14. |
| 16 | PASS | Independent audit verified the archives, install and upgrade evidence, interpreter results and five final verdicts. No open technical findings. |
| 17 | Ready | Release branch `release/1.0.0`; merge and registry verification are recorded separately. |
| 18 | PASS | All 14 injected author mutations were detected by the witnesses below. Witnesses passed before and after the round, and the tracked diff was clean on restoration. |
| 19 | PASS | All five independent lenses converged; details below. |

## Interpreter results

| Windows CPython | Source passed | Installed wheel passed | Source / wheel time |
| --- | ---: | ---: | ---: |
| 3.10.19 (uv) | 337 | 334 | 46.52 s / 36.07 s |
| 3.11.9 | 337 | 334 | 39.33 s / 29.89 s |
| 3.11.11 (Blender) | 337 | 334 | 55.65 s / 44.17 s |
| 3.12.12 (uv) | 337 | 334 | 39.57 s / 30.64 s |
| 3.13.2 | 337 | 334 | 32.78 s / 24.64 s |
| 3.13.17 | 337 | 334 | 32.62 s / 25.68 s |
| 3.14.2 (uv) | 337 | 334 | 36.35 s / 26.40 s |
| 3.14.2t (GIL disabled) | 337 | 334 | 41.06 s / 28.37 s |

All rows had zero failures, errors or skips. Each source run included the three build-and-install cases; the separate installed-wheel suite omitted only those three cases and checked its import resolved from the isolated environment. All eight paired runs used R13. R14 only adds the changelog note: source, test fixtures, configuration and wheel bytes match R13. No 3.13t executable was found in the launcher registry, uv store or known local interpreter paths.

The portable 3.14.6 source run on R13 also passed all 337 cases, including all three installed CLI tests. Ubuntu 3.14.4 under WSL ran on exact R14: 337 source cases in 19.62 s and 334 installed-wheel cases in 16.26 s, with no failures, errors or skips. The test identities match the corresponding Windows groups.

## Independent QA

| Lens | Result | Evidence |
| --- | --- | --- |
| A: API and docs | PASS | 55 exact R14 tests, 12 actual closed-pipe subprocess cases, six examples, ten signatures, and 15 byte-identical normal CLI fixtures compared with R9. |
| B: Correctness and references | PASS | 1,673 independent live ICU cardinals, 16 Decimal context controls and 25 long-number CLI paths. All oracle inputs match R13; three actual broken pipes rerun on R14. |
| C: Robustness | PASS | 32 real closed-pipe cases on Windows and Ubuntu, with healthy and legitimate-error controls. Code unchanged from R12; exact R14 reran five failure-origin and six unrelated-error probes on each OS. |
| D: Packaging and end to end | PASS | Both archives, direct install, same-environment PyPI upgrade, sdist rebuild and Windows/Ubuntu interpreter suites independently verified. |
| E: Contract strength | PASS | All 11 independent mutations detected on R13, with all 12 package files restored after each. R14 source, tests, configuration and wheel are identical. |

## Mutation evidence

| Mutation | Witness |
| --- | --- |
| Shift parse start | `test_parse_promise` |
| Lower exact fraction to int | `test_exact_value_promises` |
| Add one to exact decimal | `test_exact_value_promises` |
| Whole fractions returned as int | `test_parsed_number_promise` |
| Swap numerator and denominator | `test_words_to_num_promise` |
| Drop negative sign in the speller | `test_num_to_words_promise` |
| Drop tens hyphen | `test_num_to_words_promise` |
| Shorten matching window below 160 | `test_long_decimal_can_split_at_the_matching_window` |
| Reverse match groups | `test_find_numbers_promise` |
| Echo the unknown input | `test_unknown_text_stays_out_of_messages` |
| Usage status 2 instead of 1 | `test_bad_arguments_are_not_echoed` |
| Skip alternate available prefixes | `test_finder_agrees_with_a_seeded_full_prefix_scan` |
| Restore direct integer conversion | `test_numeric_tokens_under_minimum_integer_conversion_limit` |
| Restore direct CLI integer string | `test_numeric_tokens_under_minimum_integer_conversion_limit` |


Wheel SHA-256: 421f483d6ea5fa83f72c80ddff20e68b933f3655e64739e8998bda82955b34db

Source distribution SHA-256: 61dbadfb24f1948123ba430abe909da2f6f57e98a390351830539732cf6d3e62




### Contract-strength follow-up

| Independent finding | Witness added and rerun |
| --- | --- |
| Accept a whole fraction as a mixed-number tail by relaxing the upper bound | `test_whole_fraction_is_not_a_valid_mixed_number_tail`; standalone two halves remains valid, while the mixed form produces the typed error at the conjunction. |
| Merge numeric phrases across a semicolon | `test_punctuation_separates_number_matches`; both values and exact spans are pinned. |

The mutation lens reran its complete independent 11-mutation round on R13 and passed.
The 11 independent mutations are a separate round, not an additive total.
