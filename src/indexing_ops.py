"""Part C - Indexing (dense/sparse arithmetic and a small B+ tree)."""
from __future__ import annotations
import math


# --------------------------------------------------------------------------- #
# C1 - dense vs sparse index sizes
# --------------------------------------------------------------------------- #
def index_sizes(records, records_per_block, entries_per_block):
    data_blocks = math.ceil(records / records_per_block)
    dense_entries = records              # one entry per record
    sparse_entries = data_blocks         # one entry per data block
    return {
        "data_blocks": data_blocks,
        "dense_entries": dense_entries,
        "sparse_entries": sparse_entries,
        "dense_blocks": math.ceil(dense_entries / entries_per_block),
        "sparse_blocks": math.ceil(sparse_entries / entries_per_block),
    }


# --------------------------------------------------------------------------- #
# C2 - B+ tree (max 3 keys per node; leaf split 2 + 2, copy-up of right[0])
# --------------------------------------------------------------------------- #
class Node:
    def __init__(self, leaf=True):
        self.leaf, self.keys, self.children = leaf, [], []


class BPlusTree:
    MAX_KEYS = 3

    def __init__(self):
        self.root = Node(leaf=True)
        self.log = []  # human-readable events (e.g. split notes)

    # ---- insertion ----
    def insert(self, key):
        split = self._insert(self.root, key)
        if split:  # root overflowed -> tree grows one level
            sep, right = split
            new_root = Node(leaf=False)
            new_root.keys, new_root.children = [sep], [self.root, right]
            self.root = new_root

    def _insert(self, node, key):
        if node.leaf:
            node.keys.append(key)
            node.keys.sort()
            if len(node.keys) > self.MAX_KEYS:
                return self._split_leaf(node)
            return None
        i = sum(key >= k for k in node.keys)
        split = self._insert(node.children[i], key)
        if split:
            sep, right = split
            node.keys.insert(i, sep)
            node.children.insert(i + 1, right)
            if len(node.keys) > self.MAX_KEYS:
                return self._split_internal(node)
        return None

    def _split_leaf(self, node):
        mid = len(node.keys) // 2  # 4 keys -> 2 + 2
        right = Node(leaf=True)
        right.keys, node.keys = node.keys[mid:], node.keys[:mid]
        self.log.append(f"Leaf overflow -> {node.keys} | {right.keys}; copy up {right.keys[0]}")
        return right.keys[0], right  # COPY up (key stays in the leaf)

    def _split_internal(self, node):
        mid = len(node.keys) // 2
        sep = node.keys[mid]  # MOVE up for internal nodes
        right = Node(leaf=False)
        right.keys, right.children = node.keys[mid + 1:], node.children[mid + 1:]
        node.keys, node.children = node.keys[:mid], node.children[:mid + 1]
        return sep, right

    # ---- inspection ----
    def levels(self):
        out, level = [], [self.root]
        while level:
            out.append([n.keys.copy() for n in level])
            level = [c for n in level for c in n.children]
        return out

    def height(self):
        """Number of levels (a single root leaf has height 1)."""
        h, n = 1, self.root
        while not n.leaf:
            n, h = n.children[0], h + 1
        return h

    def leaf_chain(self):
        n = self.root
        while not n.leaf:
            n = n.children[0]
        return [n.keys.copy()]  # leaves are linked left-to-right in a real tree


def b_plus_trace(keys):
    t, snaps = BPlusTree(), []
    for k in keys:
        before = len(t.log)
        t.insert(k)
        snaps.append({"key": k, "levels": t.levels(), "event": t.log[before:]})
    return t, snaps
