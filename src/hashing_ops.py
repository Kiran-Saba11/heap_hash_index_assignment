"""Part B - Hashing."""
from __future__ import annotations
import time


# --------------------------------------------------------------------------- #
# B1 - separate chaining
# --------------------------------------------------------------------------- #
def chaining_table(keys, m):
    table = [[] for _ in range(m)]
    steps = []
    for k in keys:
        b = k % m
        table[b].append(k)  # new keys go at the END of the chain
        steps.append({"key": k, "bucket": b})
    return table, steps, len(keys) / m


# --------------------------------------------------------------------------- #
# B2 - open addressing, linear probing
# --------------------------------------------------------------------------- #
def linear_probing_table(keys, m):
    table = [None] * m
    steps = []
    for k in keys:
        home = k % m
        i, probes = home, [home]
        while table[i] is not None:
            i = (i + 1) % m
            probes.append(i)
        table[i] = k
        steps.append({"key": k, "home": home, "probes": probes, "slot": i})
    return table, steps, sum(x is not None for x in table) / m


# --------------------------------------------------------------------------- #
# B3 - bad table size
# --------------------------------------------------------------------------- #
def bucket_distribution(keys, m):
    counts = [0] * m
    for k in keys:
        counts[k % m] += 1
    return counts


# --------------------------------------------------------------------------- #
# B4 - two_sum
# --------------------------------------------------------------------------- #
def two_sum(nums, target):
    """Indices of two numbers adding up to ``target`` - single pass, hash table.

    Average time O(n), space O(n).
    """
    seen = {}  # value -> index
    for i, x in enumerate(nums):
        need = target - x
        if need in seen:
            return [seen[need], i]
        seen[x] = i
    return None


def two_sum_brute_force(nums, target):
    """Reference O(n^2) version used for comparison and testing."""
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return None


def benchmark_two_sum(n=3000):
    """Worst case for both: the answer is the last pair."""
    nums = list(range(n))
    target = (n - 1) + (n - 2)
    t0 = time.perf_counter(); two_sum(nums, target); fast = time.perf_counter() - t0
    t0 = time.perf_counter(); two_sum_brute_force(nums, target); slow = time.perf_counter() - t0
    return {"n": n, "hash_ms": fast * 1000, "brute_ms": slow * 1000,
            "speedup": slow / fast if fast else float("inf")}
