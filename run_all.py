#!/usr/bin/env python3
"""Run the whole assignment: tests -> console summary -> HTML report.

Usage:  python run_all.py
"""
import os, sys, webbrowser
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src import heap_ops as H, hashing_ops as S, indexing_ops as I
from src.report_builder import build_report


def banner(t): print(f"\n{'=' * 60}\n  {t}\n{'=' * 60}")


def main():
    banner("PART A - HEAP")
    heap, steps = H.insertion_trace([20, 15, 30, 10, 25, 40])
    for s in steps:
        print(f"  insert {s['key']:>2} -> {s['array']}   swaps: {[(x, y) for _, _, x, y in s['swaps']]}")
    top, after, _ = H.extract_max(heap)
    print(f"  A2 extract-max -> {top}, heap now {after}")
    built, bsteps = H.build_min_heap_bottom_up([9, 4, 7, 1, 8, 2])
    for s in bsteps:
        print(f"  A3 sift-down idx {s['index']} -> {s['array']}")
    print(f"  A3 result {built}   (O(n))")
    print(f"  A4 is_max_heap({after}) = {H.is_max_heap(after)}")

    banner("PART B - HASHING")
    t, _, lf = S.chaining_table([50, 700, 76, 85, 92, 73, 101], 7)
    for i, ch in enumerate(t): print(f"  [{i}] {' -> '.join(map(str, ch)) or '-'}")
    print(f"  load factor = {lf:.2f}")
    t2, _, lf2 = S.linear_probing_table([10, 22, 31, 4, 15, 28, 17], 11)
    print(f"  B2 table = {t2}\n  load factor = {lf2:.3f}  (8/11 = {8/11:.3f} > 0.7 -> rehash on next insert)")
    print(f"  B4 two_sum([2,7,11,15], 9) = {S.two_sum([2, 7, 11, 15], 9)}")

    banner("PART C - INDEXING")
    print(" ", I.index_sizes(100_000, 10, 100))
    tree, snaps = I.b_plus_trace([10, 20, 30, 40, 50])
    for s in snaps: print(f"  insert {s['key']} -> {s['levels']}")
    print(f"  height = {tree.height()}")

    banner("TESTS")
    import subprocess
    subprocess.run([sys.executable, os.path.join("tests", "test_all.py")], check=True)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "report.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(build_report())
    banner("DONE")
    print(f"  Report written to: {out}")
    if "--no-open" not in sys.argv:
        webbrowser.open("file://" + out)


if __name__ == "__main__":
    main()
