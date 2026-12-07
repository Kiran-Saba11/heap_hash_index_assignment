"""Builds a self-contained, print-ready HTML report from the live solutions."""
from __future__ import annotations
import html, inspect, datetime, base64, os
from . import heap_ops as H, hashing_ops as S, indexing_ops as I

esc = html.escape

# ---- Cover-page details (edit here if anything changes) ---------------------
STUDENT = "Kiran Saba"
ROLL_NO = "2025-KIU-BS3032"
INSTRUCTOR = "Sir Aftab"
COURSE = "Data Structures"
DEPARTMENT = "Department of AI"
LOGO = os.path.join(os.path.dirname(__file__), "assets", "kiu_logo.png")

CSS = """
:root{--ink:#0f172a;--mut:#64748b;--line:#e2e8f0;--bg:#f6f7fb;--card:#fff;--ind:#4f46e5;--ind2:#7c3aed;
--gold:#d4a017;--ok:#059669;--warn:#d97706;--hi:#fde68a;--sw:#c7d2fe}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 -apple-system,"Segoe UI",Inter,Roboto,Helvetica,Arial,sans-serif}
.hero{background:radial-gradient(1200px 400px at 85% -10%,#7c3aed55,transparent),linear-gradient(135deg,#0b1020,#1e1b4b 60%,#312e81);
color:#fff;padding:64px 24px 80px}
.wrap{max-width:1040px;margin:0 auto}
.eyebrow{letter-spacing:.2em;text-transform:uppercase;font-size:12px;color:#c4b5fd;font-weight:600}
.hero h1{font-size:clamp(30px,5vw,48px);line-height:1.1;margin:12px 0 10px;font-weight:800;letter-spacing:-.02em}
.hero p{color:#c7d2fe;max-width:640px;margin:0}
.stats{display:flex;gap:14px;flex-wrap:wrap;margin-top:28px}
.stat{background:#ffffff14;border:1px solid #ffffff26;border-radius:14px;padding:12px 18px;backdrop-filter:blur(6px)}
.stat b{display:block;font-size:22px;color:#fff}.stat span{font-size:12px;color:#c7d2fe;text-transform:uppercase;letter-spacing:.08em}
nav{position:sticky;top:0;z-index:5;background:#ffffffee;backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
nav .wrap{display:flex;gap:6px;padding:10px 24px;overflow-x:auto}
nav a{color:var(--ink);text-decoration:none;font-weight:600;font-size:14px;padding:6px 14px;border-radius:999px;white-space:nowrap}
nav a:hover{background:#eef2ff;color:var(--ind)}
main{margin-top:0}
.cover{background:#fff;font-family:"Times New Roman",Times,Georgia,serif;text-align:center;padding:56px 24px 70px;border-bottom:1px solid var(--line)}
.cover .wrap{max-width:720px}
.cover img{width:150px;height:auto;display:block;margin:0 auto 16px}
.cover .uni{color:#1f3864;font-size:22px;font-weight:700;letter-spacing:.01em;margin:0}
.cover .sub{font-size:15.5px;margin:4px 0 0;color:#111}
.cover hr{border:0;border-top:1.5px solid #333;margin:26px 0 30px}
.cover .lab{letter-spacing:.35em;color:#2e75b6;font-weight:700;font-size:15px;text-transform:uppercase;margin:0 0 10px}
.cover h1{color:#1f3864;font-size:clamp(28px,4.4vw,38px);margin:0 0 8px;line-height:1.15}
.cover .tag{font-style:italic;color:#444;font-size:15px;margin:0 0 44px}
.cover table{width:82%;margin:0 auto;border:1.5px solid #111;font-size:16px;text-align:left}
.cover td{border:1px solid #111;padding:9px 14px;color:#111;background:#fff}
.cover td:first-child{width:34%;font-weight:700;color:#1f3864;background:#fff;text-transform:none;letter-spacing:0;font-size:16px}
.cover td{text-align:left;font-variant-numeric:normal}
section.part{margin-bottom:44px}
.part-head{display:flex;align-items:center;gap:16px;margin:36px 0 18px}
.badge{width:48px;height:48px;border-radius:14px;background:linear-gradient(135deg,var(--ind),var(--ind2));color:#fff;
display:grid;place-items:center;font-weight:800;font-size:20px;box-shadow:0 8px 20px #4f46e540}
.part-head h2{margin:0;font-size:26px;letter-spacing:-.01em}.part-head small{color:var(--mut);display:block;font-size:13px}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:26px 28px;margin-bottom:18px;
box-shadow:0 1px 2px #0f172a0a,0 10px 30px -12px #0f172a1f;break-inside:avoid}
.card h3{margin:0 0 4px;font-size:19px}
.marks{float:right;background:#eef2ff;color:var(--ind);border-radius:999px;padding:2px 12px;font-size:12px;font-weight:700}
.q{color:var(--mut);margin:6px 0 16px;font-size:15px}
h4{margin:20px 0 8px;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--mut)}
.arr{display:flex;flex-wrap:wrap;gap:4px;margin:6px 0}
.cell{min-width:46px;text-align:center;border:1.5px solid #cbd5e1;border-radius:8px;background:#fff;padding:5px 6px 2px;font-weight:700;
font-variant-numeric:tabular-nums}
.cell i{display:block;font-style:normal;font-weight:500;font-size:10px;color:var(--mut)}
.cell.hi{background:var(--hi);border-color:var(--gold)}.cell.sw{background:var(--sw);border-color:var(--ind)}
.cell.ok{background:#d1fae5;border-color:var(--ok)}.cell.empty{color:#cbd5e1;border-style:dashed}
.step{display:grid;grid-template-columns:150px 1fr;gap:14px;padding:12px 0;border-top:1px dashed var(--line);align-items:start}
.step:first-of-type{border-top:0}.step .lab{font-weight:700;font-size:14px}.step .lab small{display:block;color:var(--mut);font-weight:500}
.swp{display:inline-block;background:#eef2ff;color:var(--ind);border-radius:6px;padding:0 8px;font-size:12px;font-weight:600;margin:2px 4px 2px 0}
.noswap{color:var(--mut);font-size:13px}
.answer{margin-top:16px;padding:14px 18px;border-radius:12px;background:linear-gradient(135deg,#ecfdf5,#f0fdf4);border:1px solid #a7f3d0;color:#064e3b}
.answer b{color:#065f46}
.note{margin-top:14px;padding:12px 16px;border-radius:12px;background:#fffbeb;border:1px solid #fde68a;color:#78350f;font-size:14.5px}
pre{background:#0b1020;color:#e2e8f0;border-radius:14px;padding:18px 20px;overflow:auto;font:13px/1.6 "SF Mono",Menlo,Consolas,monospace;margin:10px 0}
table{border-collapse:collapse;width:100%;font-size:14.5px;margin:8px 0}
th{background:#f1f5f9;text-align:left;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--mut)}
th,td{padding:9px 12px;border-bottom:1px solid var(--line)}td.num{text-align:right;font-variant-numeric:tabular-nums;font-weight:600}
.chain{display:flex;align-items:center;gap:6px;flex-wrap:wrap}
.arrow{color:#94a3b8}.node{background:#eef2ff;border:1.5px solid #a5b4fc;border-radius:8px;padding:2px 12px;font-weight:700}
.bucket{display:grid;grid-template-columns:70px 1fr;gap:10px;align-items:center;padding:6px 0}
.bucket .idx{background:#0f172a;color:#fff;border-radius:8px;text-align:center;font-weight:700;font-size:13px;padding:4px 0}
.nil{color:#94a3b8;font-size:13px}
.tree{display:flex;flex-direction:column;align-items:center;gap:26px;margin:10px 0;overflow:auto;padding:6px}
.lvl{display:flex;gap:22px;justify-content:center}
.bn{display:flex;border:2px solid var(--ind);border-radius:10px;overflow:hidden;background:#fff}
.bn span{padding:6px 12px;font-weight:700;border-right:1px solid #c7d2fe}.bn span:last-child{border-right:0}
.bn.leaf{border-color:var(--ok)}.bn.leaf span{border-color:#a7f3d0}
.legend{font-size:12px;color:var(--mut);margin-top:6px}
.legend b{display:inline-block;width:10px;height:10px;border-radius:3px;margin:0 4px 0 12px;vertical-align:middle}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:16px}
@media(max-width:720px){.grid2{grid-template-columns:1fr}.step{grid-template-columns:1fr}}
footer{text-align:center;color:var(--mut);font-size:13px;padding:30px 0 50px}
@media print{.cover{page-break-after:always;break-after:page;min-height:0;padding:40px 24px;border:0}nav{display:none}body{background:#fff}main{margin-top:0}.card{box-shadow:none}
.hero,.badge,.cell,pre{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
"""


# ------------------------------ small HTML helpers ------------------------------ #
def arr(a, hi=(), sw=(), ok=(), show_idx=True):
    cells = []
    for i, v in enumerate(a):
        cls = "cell" + (" sw" if i in sw else " hi" if i in hi else " ok" if i in ok else "")
        if v is None:
            cls, v = "cell empty", "-"
        cells.append(f'<div class="{cls}">{v}{f"<i>{i}</i>" if show_idx else ""}</div>')
    return f'<div class="arr">{"".join(cells)}</div>'


def swaps_html(swaps):
    if not swaps:
        return '<span class="noswap">no swap needed</span>'
    return "".join(f'<span class="swp">swap {x} &harr; {y}</span>' for _, _, x, y in swaps)


def code(fn):
    return f"<pre>{esc(inspect.getsource(fn))}</pre>"


def card(title, marks, question, body):
    return (f'<div class="card"><span class="marks">{marks} marks</span><h3>{title}</h3>'
            f'<div class="q">{question}</div>{body}</div>')


def answer(t): return f'<div class="answer">{t}</div>'
def note(t): return f'<div class="note">{t}</div>'


def btree_html(levels):
    out = []
    for d, lvl in enumerate(levels):
        leaf = d == len(levels) - 1
        nodes = "".join(f'<div class="bn{" leaf" if leaf else ""}">' +
                        "".join(f"<span>{k}</span>" for k in n) + "</div>" for n in lvl)
        out.append(f'<div class="lvl">{nodes}</div>')
    return f'<div class="tree">{"".join(out)}</div>'


def heap_tree_svg(a, hi=()):
    """Small SVG drawing of an array-backed binary heap."""
    if not a:
        return ""
    depth = len(a).bit_length()
    W, dy, r = 520, 62, 19
    pos = {}
    for i in range(len(a)):
        d = (i + 1).bit_length() - 1
        k = i - (2 ** d - 1)
        pos[i] = (W * (k + 0.5) / 2 ** d, 28 + d * dy)
    lines = "".join(f'<line x1="{pos[(i-1)//2][0]:.0f}" y1="{pos[(i-1)//2][1]}" x2="{pos[i][0]:.0f}" y2="{pos[i][1]}" '
                    f'stroke="#cbd5e1" stroke-width="2"/>' for i in range(1, len(a)))
    nodes = "".join(
        f'<circle cx="{pos[i][0]:.0f}" cy="{pos[i][1]}" r="{r}" fill="{"#fde68a" if i in hi else "#eef2ff"}" '
        f'stroke="{"#d4a017" if i in hi else "#6366f1"}" stroke-width="2"/>'
        f'<text x="{pos[i][0]:.0f}" y="{pos[i][1]+5}" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">{v}</text>'
        for i, v in enumerate(a))
    return (f'<svg viewBox="0 0 {W} {28 + (depth-1)*dy + 30}" style="width:100%;max-width:{W}px;display:block;margin:8px auto">'
            f'{lines}{nodes}</svg>')


# ------------------------------------ PART A ------------------------------------ #
def part_a():
    keys = [20, 15, 30, 10, 25, 40]
    heap, steps = H.insertion_trace(keys)
    rows = ""
    for s in steps:
        sw = {i for sp in s["swaps"] for i in sp[:2]}
        rows += (f'<div class="step"><div class="lab">Insert {s["key"]}<small>{len(s["swaps"])} swap(s)</small></div>'
                 f'<div>{arr(s["array"], sw=sw)}{swaps_html(s["swaps"])}</div></div>')
    a1 = card("A1. Insertion trace", 4,
              "Insert 20, 15, 30, 10, 25, 40 one at a time into an empty max-heap.",
              rows + '<div class="legend"><b style="background:#c7d2fe"></b>element involved in a swap (sift-up)</div>'
              + "<h4>Final heap as a tree</h4>" + heap_tree_svg(heap)
              + answer(f"<b>Final array:</b> {heap}"))

    top, after, sw2 = H.extract_max(heap)
    a2 = card("A2. Extract-max", 4, "Perform one extract-max on the final heap from A1.",
              f"<h4>Step 1 - remove root, move last element to the root</h4>{arr([heap[-1]] + heap[1:-1])}"
              f"<h4>Step 2 - sift down</h4>{swaps_html(sw2)}{arr(after, ok=range(len(after)))}"
              f"{heap_tree_svg(after)}"
              + answer(f"<b>Value returned:</b> {top} &nbsp;|&nbsp; <b>Array afterwards:</b> {after}"))

    start = [9, 4, 7, 1, 8, 2]
    built, bsteps = H.build_min_heap_bottom_up(start)
    rows = f'<div class="step"><div class="lab">Start<small>n = 6, last non-leaf = index 2</small></div><div>{arr(start)}</div></div>'
    for s in bsteps:
        sw = {i for sp in s["swaps"] for i in sp[:2]}
        rows += (f'<div class="step"><div class="lab">Sift down index {s["index"]}<small>value {s["value"]}</small></div>'
                 f'<div>{arr(s["array"], sw=sw)}{swaps_html(s["swaps"])}</div></div>')
    _, ins_swaps = H.build_min_heap_by_insertion_swaps(start)
    bu_swaps = sum(len(s["swaps"]) for s in bsteps)
    a3 = card("A3. Bottom-up build (min-heap)", 6,
              "Build a min-heap from [9, 4, 7, 1, 8, 2] using sift-down from the last non-leaf node.",
              rows + heap_tree_svg(built)
              + answer(f"<b>Result:</b> {built}<br><b>Time complexity:</b> O(n)")
              + note("<b>Why better than n inserts?</b> One-by-one insertion costs O(n log n) because every key may "
                     "sift up through log n levels, whereas bottom-up does most of its work on the many nodes near the "
                     "leaves, which can only move a few levels, so the total work sums to O(n)."
                     f"<br><small>On this input: bottom-up used {bu_swaps} swaps vs {ins_swaps} for repeated insertion.</small>"))

    tests = [([9, 5, 6, 1, 2], True), ([9, 5, 6, 7], False), ([], True), ([5], True), ([5, 5, 5], True),
             ([40, 25, 30, 10, 15, 20], True), ([1, 2, 3], False)]
    trows = "".join(f"<tr><td>{t}</td><td>{H.is_max_heap(t)}</td><td>{'&check;' if H.is_max_heap(t) == e else '&cross;'}</td></tr>"
                    for t, e in tests)
    a4 = card("A4. is_max_heap(a)", 6,
              "Return True if the array satisfies the max-heap property (left = 2i+1, right = 2i+2).",
              code(H.is_max_heap)
              + f"<table><tr><th>Input</th><th>Output</th><th>As expected</th></tr>{trows}</table>"
              + answer("<b>Time complexity: O(n)</b> - each non-leaf node (about n/2) is compared with its children once. "
                       "<b>Space: O(1).</b>"))
    return a1 + a2 + a3 + a4


# ------------------------------------ PART B ------------------------------------ #
def part_b():
    ks = [50, 700, 76, 85, 92, 73, 101]
    table, steps, lf = S.chaining_table(ks, 7)
    calc = "".join(f"<tr><td>{s['key']}</td><td>{s['key']} mod 7</td><td class='num'>{s['bucket']}</td></tr>" for s in steps)
    buckets = ""
    for i, ch in enumerate(table):
        chain = ('<span class="arrow">&rarr;</span>'.join(f'<span class="node">{k}</span>' for k in ch)
                 + ('<span class="arrow">&rarr;</span><span class="nil">null</span>' if ch else '<span class="nil">empty</span>'))
        buckets += f'<div class="bucket"><div class="idx">[{i}]</div><div class="chain">{chain}</div></div>'
    b1 = card("B1. Separate chaining", 4, "m = 7, h(k) = k mod 7; insert 50, 700, 76, 85, 92, 73, 101.",
              f'<div class="grid2"><div><table><tr><th>Key</th><th>Hash</th><th>Bucket</th></tr>{calc}</table></div>'
              f"<div>{buckets}</div></div>"
              + answer(f"<b>Load factor &alpha; = n / m = {len(ks)} / 7 = {lf:.2f}</b> (average chain length 1; "
                       "bucket 1 holds the longest chain, 3 keys)."))

    ks2 = [10, 22, 31, 4, 15, 28, 17]
    t2, st2, lf2 = S.linear_probing_table(ks2, 11)
    rows = ""
    for s in st2:
        coll = len(s["probes"]) > 1
        path = " &rarr; ".join(str(p) for p in s["probes"])
        rows += (f"<tr><td>{s['key']}</td><td>{s['key']} mod 11 = {s['home']}</td><td>{path}</td>"
                 f"<td class='num'>{s['slot']}</td><td>{'collision' if coll else '-'}</td></tr>")
    after8 = (8 / 11)
    b2 = card("B2. Open addressing (linear probing)", 6,
              "(a) m = 11, h(k) = k mod 11; insert 10, 22, 31, 4, 15, 28, 17. (b) Load factor and rehash decision.",
              f"<h4>(a) Insertion working</h4><table><tr><th>Key</th><th>Home slot</th><th>Probe sequence</th>"
              f"<th>Final slot</th><th>Note</th></tr>{rows}</table>"
              f"<h4>Final table</h4>{arr(t2, ok=[i for i, x in enumerate(t2) if x is not None])}"
              + answer(f"<b>Final table:</b> index 0 = 22, 4 = 4, 5 = 15, 6 = 28, 7 = 17, 9 = 31, 10 = 10; indices 1, 2, 3, 8 empty.")
              + f"<h4>(b) Load factor</h4>"
              + answer(f"<b>&alpha; = 7 / 11 = {lf2:.3f}</b> &lt; 0.7 &rarr; <b>No, do not rehash yet.</b><br>"
                       f"Inserting one more key makes &alpha; = 8 / 11 = {after8:.3f} &gt; 0.7, so <b>rehashing is triggered</b> "
                       "(typically: allocate a larger prime-sized table, e.g. 23, and re-insert every key with the new hash)."))

    mult = list(range(10, 110, 10))
    d10, d11 = S.bucket_distribution(mult, 10), S.bucket_distribution(mult, 11)
    b3 = card("B3. Choosing a table size", 4,
              "m = 10, h(k) = k mod 10, every key is a multiple of 10.",
              f"<h4>Demo with keys 10, 20, ..., 100</h4>"
              f"<p><b>m = 10</b> - keys per bucket:</p>{arr(d10, hi=[0])}"
              f"<p><b>m = 11 (prime)</b> - keys per bucket:</p>{arr(d11, ok=range(11))}"
              + answer("<b>Problem:</b> k mod 10 is always 0 for a multiple of 10, so every key lands in bucket 0 and "
                       "the other 9 buckets are never used. The table degenerates into a single linked list (or one long "
                       "probe cluster).<br><b>Effect:</b> search, insert and delete drop from average O(1) to O(n).<br>"
                       "<b>Fix:</b> use a <b>prime table size</b> (e.g. 11 or 13), which shares no common factor with the keys "
                       "so they spread out. (A better hash function, e.g. multiplicative hashing, also works.)"))

    cases = [([2, 7, 11, 15], 9), ([3, 2, 4], 6), ([3, 3], 6), ([1, 2, 3], 99)]
    trows = "".join(f"<tr><td>{n}</td><td>{t}</td><td>{S.two_sum(n, t)}</td></tr>" for n, t in cases)
    bm = S.benchmark_two_sum()
    b4 = card("B4. two_sum(nums, target)", 6,
              "Return indices of two numbers adding to target, in one pass using a hash table.",
              code(S.two_sum)
              + f"<table><tr><th>nums</th><th>target</th><th>Result</th></tr>{trows}</table>"
              + answer("<b>Average time: O(n)</b> (one pass, O(1) average dict lookup). <b>Space: O(n)</b>.")
              + f"<h4>Comparison with brute force</h4><table><tr><th>Approach</th><th>Time</th><th>Space</th>"
                f"<th>Measured (n = {bm['n']:,}, worst case)</th></tr>"
                f"<tr><td>Hash table, one pass</td><td>O(n)</td><td>O(n)</td><td class='num'>{bm['hash_ms']:.2f} ms</td></tr>"
                f"<tr><td>Brute force (nested loops)</td><td>O(n&sup2;)</td><td>O(1)</td><td class='num'>{bm['brute_ms']:.0f} ms</td></tr></table>"
              + note(f"Hashing trades O(n) extra memory for a speed-up of roughly <b>{bm['speedup']:,.0f}&times;</b> at this size, "
                     "and the gap widens as n grows. (Timings vary per machine.)"))
    return b1 + b2 + b3 + b4


# ------------------------------------ PART C ------------------------------------ #
def part_c():
    r = I.index_sizes(100_000, 10, 100)
    c1 = card("C1. Dense and sparse indexes", 4,
              "100,000 records, 10 per block; 100 index entries per block.",
              f"<table><tr><th></th><th>Index entries</th><th>Working</th><th>Blocks occupied</th><th>Working</th></tr>"
              f"<tr><td><b>Dense</b></td><td class='num'>{r['dense_entries']:,}</td><td>one per record</td>"
              f"<td class='num'>{r['dense_blocks']:,}</td><td>100,000 / 100</td></tr>"
              f"<tr><td><b>Sparse</b></td><td class='num'>{r['sparse_entries']:,}</td><td>one per data block (100,000 / 10)</td>"
              f"<td class='num'>{r['sparse_blocks']:,}</td><td>10,000 / 100</td></tr></table>"
              + answer(f"<b>(a)</b> Dense = {r['dense_entries']:,} entries; Sparse = {r['sparse_entries']:,} entries.<br>"
                       f"<b>(b)</b> Dense = {r['dense_blocks']:,} blocks; Sparse = {r['sparse_blocks']:,} blocks "
                       "(the sparse index is 10&times; smaller, but needs the file to be sorted)."))

    t, snaps = I.b_plus_trace([10, 20, 30, 40, 50])
    rows = ""
    for s in snaps:
        ev = f'<div class="note" style="margin:6px 0">{esc(s["event"][0])}</div>' if s["event"] else ""
        rows += (f'<div class="step"><div class="lab">Insert {s["key"]}</div><div>{btree_html(s["levels"])}{ev}</div></div>')
    c2 = card("C2. B+ tree insertion", 5,
              "Max 3 keys per node; overflow at 4 keys splits 2 + 2 and copies the smallest right key up. "
              "Insert 10, 20, 30, 40, 50.",
              rows + '<div class="legend"><b style="background:#6366f1"></b>internal node<b style="background:#059669"></b>leaf node</div>'
              + "<h4>Tree after the split (after inserting 40)</h4>" + btree_html(snaps[3]["levels"])
              + "<h4>Final tree</h4>" + btree_html(t.levels())
              + answer(f"<b>Height = {t.height()}</b> (two levels: one root + one leaf level, i.e. 1 edge from root to leaf). "
                       "Leaves [10, 20] &rarr; [30, 40, 50] are chained left-to-right."))

    rows = ("<tr><td><code>WHERE emp_id = 1042</code></td><td><b>Hash index</b> (a B+ tree also works)</td>"
            "<td>Exact-match lookup on a unique key: hashing finds the record in ~O(1) versus O(log n) for a tree.</td></tr>"
            "<tr><td><code>WHERE salary BETWEEN 40000 AND 60000</code></td><td><b>B+ tree</b></td>"
            "<td>Range query. Keys are sorted: seek to 40000 and scan the linked leaves to 60000. A hash scatters "
            "neighbouring values, so it cannot do ranges.</td></tr>"
            "<tr><td><code>ORDER BY name</code></td><td><b>B+ tree</b></td>"
            "<td>Leaves already hold names in sorted order, so a leaf scan returns rows in order with no extra sort. "
            "Hash order is arbitrary.</td></tr>")
    c3 = card("C3. Choosing an index", 5, "Hash or B+ tree for each query on employee(emp_id, name, salary, dept)?",
              f"<table><tr><th>Query</th><th>Best index</th><th>Why</th></tr>{rows}</table>")

    c4 = card("C4. Short answers", 6, "Three conceptual questions.",
              answer("<b>(a) B+ tree vs binary search tree on disk.</b> Disk cost is measured in block reads. A B+ tree node is "
                     "sized to one block and has a very high fan-out (hundreds of children), so the tree is short "
                     "(typically 3-4 levels, i.e. 3-4 reads). A binary tree has fan-out 2, so it is far deeper (about log<sub>2</sub> n "
                     "reads), and its scattered nodes waste I/O.")
              + answer("<b>(b) Why leaves are linked.</b> Once the first match is found, a range scan or full ordered scan can "
                       "move along the leaf chain sequentially instead of climbing back to the parent each time, which makes "
                       "range queries fast and I/O-friendly.")
              + answer("<b>(c) Two costs of an index.</b> (1) <b>Storage</b>: extra disk space for the index structure. "
                       "(2) <b>Slower writes</b>: every INSERT, UPDATE or DELETE must also update the index "
                       "(and may cause node splits/merges)."))
    return c1 + c2 + c3 + c4



def cover_html(today):
    logo = base64.b64encode(open(LOGO, "rb").read()).decode()
    rows = [("Course", COURSE), ("Instructor", INSTRUCTOR), ("Student", STUDENT),
            ("Roll Number", ROLL_NO), ("Date", today)]
    trs = "".join(f"<tr><td>{esc(k)}</td><td>{esc(v)}</td></tr>" for k, v in rows)
    return (f'<header class="cover"><div class="wrap"><img alt="KIU logo" src="data:image/png;base64,{logo}">'
            '<p class="uni">KARAKORAM INTERNATIONAL UNIVERSITY, GILGIT</p>'
            '<p class="sub">School of Computing &amp; Emerging Technologies</p>'
            f'<p class="sub">{esc(DEPARTMENT)}</p><hr>'
            '<p class="lab">Class Exercise</p><h1>Heap, Hashing &amp; Indexing</h1>'
            '<p class="tag">Worked solutions with step-by-step traces, Python implementations and complexity analysis</p>'
            f'<table>{trs}</table></div></header>')

# ------------------------------------ PAGE ------------------------------------ #
def build_report():
    current = datetime.date.today()
    today = f"{current.day} {current.strftime('%B %Y')}"
    parts = [("a", "A", "Heap", "A1 - A4 &middot; 20 marks", part_a()),
             ("b", "B", "Hashing", "B1 - B4 &middot; 20 marks", part_b()),
             ("c", "C", "Indexing", "C1 - C4 &middot; 20 marks", part_c())]
    sections = "".join(
        f'<section class="part" id="{i}"><div class="part-head"><div class="badge">{l}</div>'
        f"<div><h2>Part {l}: {n}</h2><small>{sub}</small></div></div>{body}</section>"
        for i, l, n, sub, body in parts)
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Heap, Hashing &amp; Indexing - Solutions</title>
<style>{CSS}</style></head><body>
{cover_html(today)}
<nav><div class="wrap"><a href="#a">Part A &middot; Heap</a><a href="#b">Part B &middot; Hashing</a><a href="#c">Part C &middot; Indexing</a></div></nav>
<main><div class="wrap">{sections}</div></main>
<footer>Generated by <code>run_all.py</code> &middot; every trace above is produced by the code in <code>src/</code></footer>
</body></html>"""
