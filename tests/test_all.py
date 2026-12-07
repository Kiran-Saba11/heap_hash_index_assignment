import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from src.heap_ops import *
from src.hashing_ops import *
from src.indexing_ops import *


def test_heap_insert_and_extract():
    heap, steps = insertion_trace([20, 15, 30, 10, 25, 40])
    assert heap == [40, 25, 30, 10, 15, 20] and is_max_heap(heap)
    top, after, _ = extract_max(heap)
    assert top == 40 and after == [30, 25, 20, 10, 15] and is_max_heap(after)


def test_bottom_up():
    h, _ = build_min_heap_bottom_up([9, 4, 7, 1, 8, 2])
    assert h == [1, 4, 2, 9, 8, 7]


def test_is_max_heap():
    assert is_max_heap([]) and is_max_heap([5]) and is_max_heap([9, 5, 6, 1, 2])
    assert not is_max_heap([1, 5]) and not is_max_heap([9, 5, 6, 7])
    assert is_max_heap([5, 5, 5])


def test_chaining():
    t, _, lf = chaining_table([50, 700, 76, 85, 92, 73, 101], 7)
    assert t == [[700], [50, 85, 92], [], [73, 101], [], [], [76]] and lf == 1.0


def test_probing():
    t, _, lf = linear_probing_table([10, 22, 31, 4, 15, 28, 17], 11)
    assert t == [22, None, None, None, 4, 15, 28, 17, None, 31, 10]
    assert abs(lf - 7 / 11) < 1e-9


def test_two_sum():
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([1, 2], 10) is None
    assert two_sum([3, 2, 4], 6) == [1, 2]


def test_index_sizes():
    r = index_sizes(100_000, 10, 100)
    assert (r["dense_entries"], r["sparse_entries"]) == (100_000, 10_000)
    assert (r["dense_blocks"], r["sparse_blocks"]) == (1_000, 100)


def test_bplus():
    t, snaps = b_plus_trace([10, 20, 30, 40, 50])
    assert snaps[3]["levels"] == [[[30]], [[10, 20], [30, 40]]]
    assert t.levels() == [[[30]], [[10, 20], [30, 40, 50]]] and t.height() == 2


if __name__ == "__main__":
    fns = [v for k, v in dict(globals()).items() if k.startswith("test_")]
    for f in fns:
        f(); print("PASS", f.__name__)
    print(f"\nAll {len(fns)} tests passed.")
