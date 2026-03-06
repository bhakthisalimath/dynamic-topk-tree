# 🌳 Dynamic Top-k Tree — Python 3

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Tests](https://img.shields.io/badge/Tests-unittest-green)
![Platform](https://img.shields.io/badge/Platform-macOS%20%7C%20Linux%20%7C%20Windows-lightgrey)

A **dynamic tree** data structure that maintains the **sum of the top-k gold values** in every subtree under structural updates (add child, move subtree, melt subtree). Implemented in **Python** with full **unit test** coverage. No external dependencies.

---

## ✨ Features

- **Node operations:** add children, update gold, query `k_sum` (sum of top-k values in subtree)
- **Tree operations:** `put(parent, child)`, `move_subtree(from, to)`, `melt_subtree(node)` (collapse subtree into node’s gold)
- **Automatic propagation:** `k_sum` is updated up the tree when structure or gold values change
- **Configurable k:** each node has its own `k`; `k_sum` is the sum of the **k** largest gold values in its subtree
- **Fully tested:** 7 unit tests (4 for `Node`, 3 for `Tree`) via Python’s `unittest`

**Use case:** Models a “dwarven mine” where each node has a gold value and we need fast answers to “what is the sum of the top-k gold in this branch?” as we restructure the mine.

---

## ✅ Versions (Important)

This project is written for **Python 3.9+** (uses built-in generics like `list[int]`). It uses only the standard library (`unittest`).

| Component | Version |
|-----------|---------|
| **Python** | **3.9+** (3.9, 3.10, 3.11, 3.12, 3.13 verified) |
| **Dependencies** | None (stdlib only) |

> On older Python (e.g. 3.7), you may see `TypeError: 'type' object is not subscriptable` for `list[int]` — use 3.9+ or change annotations to `List[int]` and `from typing import List`.

---

## 📁 Project Structure

```
dynamic-topk-tree/
├── Node.py              # Tree node: gold, k, k_sum, add_child, update_gold, etc.
├── Tree.py              # Tree: root, put(), move_subtree(), melt_subtree()
├── test_sample_node.py  # Unit tests for Node (4 tests)
├── test_sample_tree.py  # Unit tests for Tree (3 tests)
└── README.md
```

---

## 🚀 Quick Start (Mac / Linux)

### 1) Go to the project

```bash
cd dynamic-topk-tree
```

### 2) Check Python version

```bash
python3 --version
```

Expected: `Python 3.9.x` or higher (e.g. `Python 3.13.7`).

### 3) Run all tests

```bash
python3 -m unittest test_sample_node test_sample_tree -v
```

Expected: `Ran 7 tests ... OK`.

---

## 🪟 Quick Start (Windows)

```bat
cd dynamic-topk-tree
python -m unittest test_sample_node test_sample_tree -v
```

Use `python` instead of `python3` if that’s how Python is installed.

---

## 📖 How It Works

### Sample tree (from tests)

Each node stores a **gold** value and a **k** (e.g. k=1). The **k_sum** at a node is the sum of the **k** largest gold values in the subtree rooted at that node.

```
         A(5)  k_sum = 9 (max in subtree)
       /  |  \
   B(2)  C(3) D(5)
     |         k_sum = 9, 3, 5 respectively
   E(9)
```

- **A**: subtree golds {5,2,3,5,9} → top 1 = 9 → `k_sum = 9`
- **B**: subtree golds {2,9} → top 1 = 9 → `k_sum = 9`
- **C**, **D**, **E**: leaf → `k_sum = gold`

### Operations

| Operation | Effect |
|-----------|--------|
| `put(node_a, node_b)` | Add `node_b` as the last child of `node_a`. Updates `k_sum` up the tree. |
| `move_subtree(node_a, node_b)` | Detach subtree at `node_a` from its parent and add it as last child of `node_b`. Updates `k_sum` for both subtrees. |
| `melt_subtree(node)` | Remove all children of `node` and add their subtree gold totals into `node.gold`; `node` becomes a leaf. Updates `k_sum` up the tree. |

After any of these, every node’s `k_sum` stays correct without manual recomputation.

---

## 🏗️ Architecture (Technical)

### `Node` (`Node.py`)

- **Attributes:** `children`, `parent`, `gold`, `k`, `k_sum`
- **`add_child(node)`** — appends child, sets parent, then calls `_update_k_sum()` to recompute own `k_sum` and propagate upward
- **`update_gold(gold)`** — sets `gold` and triggers `_update_k_sum()` so all ancestors get updated
- **`_update_k_sum()`** — collects all gold in subtree (`_collect_all_gold_values()`), takes top-k, sets `k_sum`, recurses to parent
- **`is_external()`** — true iff no children  
- **`get_children()`** — returns list of children  
- **`return_k_sum()`** — returns current `k_sum`

### `Tree` (`Tree.py`)

- **Attributes:** `root` (a `Node` or `None`)
- **`put(node_a, node_b)`** — delegates to `node_a.add_child(node_b)`
- **`move_subtree(node_a, node_b)`** — removes `node_a` from its parent’s `children`, updates parent’s `k_sum`, then `node_b.add_child(node_a)`
- **`melt_subtree(node_a)`** — sums gold in subtree, clears `node_a.children`, sets `node_a.gold` to that sum, then updates `k_sum` upward

All structural and value changes keep `k_sum` correct via propagation in `Node`.

---

## 🧪 Tests

Tests live in:

- `test_sample_node.py` — `SampleNodeTestCases` (4 tests: `test_is_external`, `test_get_children`, `test_get_ksum`, `test_update_gold`)
- `test_sample_tree.py` — `SampleTreeTestCases` (3 tests: `test_construction`, `test_melt_subtree`, `test_move_subtree`)

### Run all tests (recommended)

```bash
python3 -m unittest test_sample_node test_sample_tree -v
```

### Run one test file

```bash
python3 -m unittest test_sample_node -v
python3 -m unittest test_sample_tree -v
```

### Run as scripts

```bash
python3 test_sample_node.py
python3 test_sample_tree.py
```

Both scripts run their own test cases when executed directly.

---

## 🧯 Troubleshooting (Common Fixes)

### 1) `TabError: inconsistent use of tabs and spaces in indentation`

The test files must use **spaces only** (no tabs). This repo is already fixed; if you see this after editing:

- Configure your editor to “Insert spaces” for Tab and use 4 spaces per indent.
- Re-open `test_sample_node.py` / `test_sample_tree.py` and ensure every indentation level is 4 spaces (no tab characters).

### 2) `python3: command not found` (Windows)

Use `py` or `python` instead:

```bat
py -m unittest test_sample_node test_sample_tree -v
```

Or install Python from [python.org](https://www.python.org/downloads/) and ensure “Add Python to PATH” is checked.

### 3) `ModuleNotFoundError: No module named 'Node'` or `'Tree'`

Run commands **from the project root** where `Node.py` and `Tree.py` live:

```bash
cd /path/to/dynamic-topk-tree
python3 -m unittest test_sample_node test_sample_tree -v
```

Do not run `unittest` from a different directory or as a script that changes `sys.path`.

### 4) `TypeError: 'type' object is not subscriptable` (e.g. `list[int]`)

You’re on Python &lt; 3.9. Either:

- Use **Python 3.9+**, or  
- In `Node.py` / `Tree.py`, replace `list[int]` with `List[int]` and add `from typing import List`.

### 5) Tests fail (e.g. `AssertionError` in `test_get_ksum` or `test_melt_subtree`)

The implementation may have been changed. The tests assume:

- **k_sum** = sum of the **k** largest gold values in the subtree (for the sample, k=1 so it’s the max).
- **melt_subtree(B)** on the sample tree: B’s subtree has gold 2+9=11, so after melt B has no children and `B.gold = 11`, `B.k_sum = 11`.

Revert local changes to `Node.py` and `Tree.py` or align the logic with these semantics.

### 6) Permission denied running a script

If you run something like `./test_sample_node.py` and get “Permission denied”, either:

```bash
chmod +x test_sample_node.py
```

or run via Python:

```bash
python3 test_sample_node.py
```

---

## 🧼 Git Hygiene

Suggested `.gitignore` (optional):

- `__pycache__/`
- `*.pyc`
- `.venv/`
- `venv/`

No build artifacts or secrets are produced by this project.

---

## 💼 Recruiter Notes (What This Demonstrates)

- **Data structures & algorithms:** Dynamic tree with maintained invariants (top-k sum) under updates.
- **Clean APIs:** Clear separation between `Node` (structure + gold + k_sum) and `Tree` (put, move, melt); propagation encapsulated in `Node`.
- **Testing:** Full coverage of core behaviour with `unittest`; tests document expected behaviour and edge cases.
- **Python:** Type hints, standard library only, runs on 3.9+; suitable as a portfolio piece for backend or algorithms-focused roles.

---

## 👩‍💻 Author

**Bhakthi Salimath**  
University of Sydney — COMP2123 / Algorithms
