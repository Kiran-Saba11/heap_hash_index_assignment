# Heap, Hashing & Indexing - Class Exercise Solutions

Complete Python solutions for all 12 questions (60 marks), with step-by-step traces.

## Quick start
```bash
python run_all.py            # prints traces, runs tests, builds + opens the report
python tests/test_all.py     # tests only
```
Requires Python 3.8+ and **no external packages**.

## Deliverables
| File | What it is |
|---|---|
| `output/report.pdf`  | Print-ready answer sheet (submit this) |
| `output/report.html` | Same report, interactive/web version |
| `src/heap_ops.py`    | Part A - insert, extract-max, bottom-up build, `is_max_heap` |
| `src/hashing_ops.py` | Part B - chaining, linear probing, `two_sum` |
| `src/indexing_ops.py`| Part C - dense/sparse sizes, B+ tree |
| `tests/test_all.py`  | 8 tests verifying every answer |

## Answer summary
| Q | Answer |
|---|---|
| A1 | Final heap `[40, 25, 30, 10, 15, 20]` |
| A2 | Returns 40; heap `[30, 25, 20, 10, 15]` |
| A3 | `[1, 4, 2, 9, 8, 7]`; O(n) |
| A4 | `is_max_heap` is O(n) |
| B1 | `[0]:700 [1]:50,85,92 [3]:73,101 [6]:76`; load factor 1.0 |
| B2 | `22 _ _ _ 4 15 28 17 _ 31 10`; load 0.636, no rehash; next insert -> 0.727, rehash |
| B3 | All keys hit bucket 0 -> O(n) search; use a prime size (e.g. 11) |
| B4 | `two_sum` O(n) average vs O(n^2) brute force |
| C1 | Dense 100,000 entries / 1,000 blocks; Sparse 10,000 entries / 100 blocks |
| C2 | Root `[30]`, leaves `[10,20] -> [30,40,50]`; height 2 |
| C3 | Hash; B+ tree; B+ tree |
| C4 | See report |
