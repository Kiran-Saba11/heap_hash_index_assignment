"""Part A - Heap.

Pure-Python heap routines that also record every step, so the report can show
the working that the assignment asks for ("show the array after each ...").
"""
from __future__ import annotations


# --------------------------------------------------------------------------- #
# Sift helpers (parametrised on a comparison so one code path serves both heaps)
# --------------------------------------------------------------------------- #
def _sift_up(a, i, better, swaps):
    while i > 0:
        p = (i - 1) // 2
        if better(a[i], a[p]):
            swaps.append((p, i, a[p], a[i]))
            a[i], a[p] = a[p], a[i]
            i = p
        else:
            break


def _sift_down(a, i, n, better, swaps):
    while True:
        l, r, top = 2 * i + 1, 2 * i + 2, i
        if l < n and better(a[l], a[top]):
            top = l
        if r < n and better(a[r], a[top]):
            top = r
        if top == i:
            break
        swaps.append((i, top, a[i], a[top]))
        a[i], a[top] = a[top], a[i]
        i = top


_max_better = lambda x, y: x > y
_min_better = lambda x, y: x < y


# --------------------------------------------------------------------------- #
# A1 - insertion trace
# --------------------------------------------------------------------------- #
def insertion_trace(keys):
    """Insert keys one at a time into an empty max-heap, recording each step."""
    heap, steps = [], []
    for k in keys:
        heap.append(k)
        swaps = []
        _sift_up(heap, len(heap) - 1, _max_better, swaps)
        steps.append({"key": k, "swaps": swaps, "array": heap.copy()})
    return heap, steps


# --------------------------------------------------------------------------- #
# A2 - extract-max
# --------------------------------------------------------------------------- #
def extract_max(heap):
    """Remove and return the max. Returns (value, new_heap, swaps)."""
    a = heap.copy()
    top = a[0]
    a[0] = a[-1]
    a.pop()
    swaps = []
    _sift_down(a, 0, len(a), _max_better, swaps)
    return top, a, swaps


# --------------------------------------------------------------------------- #
# A3 - bottom-up (Floyd) build of a min-heap
# --------------------------------------------------------------------------- #
def build_min_heap_bottom_up(arr):
    a, n, steps = arr.copy(), len(arr), []
    for i in range(n // 2 - 1, -1, -1):  # last non-leaf = n//2 - 1
        before_val, swaps = a[i], []
        _sift_down(a, i, n, _min_better, swaps)
        steps.append({"index": i, "value": before_val, "swaps": swaps, "array": a.copy()})
    return a, steps


def build_min_heap_by_insertion_swaps(arr):
    """Count swaps if the same keys were inserted one by one (for comparison)."""
    heap, total = [], 0
    for k in arr:
        heap.append(k)
        swaps = []
        _sift_up(heap, len(heap) - 1, _min_better, swaps)
        total += len(swaps)
    return heap, total


# --------------------------------------------------------------------------- #
# A4 - is_max_heap
# --------------------------------------------------------------------------- #
def is_max_heap(a):
    """Return True if list ``a`` satisfies the max-heap property.

    0-based rules: left = 2i + 1, right = 2i + 2.
    Only non-leaf nodes (i <= n//2 - 1) need checking.
    Time: O(n)   Space: O(1)
    """
    n = len(a)
    for i in range(n // 2):
        left, right = 2 * i + 1, 2 * i + 2
        if left < n and a[i] < a[left]:
            return False
        if right < n and a[i] < a[right]:
            return False
    return True
