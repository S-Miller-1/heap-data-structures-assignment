# Heap Data Structures Implementation, Analysis, and Applications

## 📌 Overview
This project implements and analyzes heap-based data structures in Python, including Heapsort and a Priority Queue. It also compares Heapsort with Quicksort using empirical testing.

---

## ⚙️ Implementations

### Heapsort
- Uses a binary max-heap
- Time Complexity: O(n log n) (best, average, worst)
- In-place sorting algorithm
- Consistent performance regardless of input

### Priority Queue
- Implemented using a max-heap
- Supports:
  - insert()
  - extract_max()
  - increase_key()
  - is_empty()

---

## 📊 Empirical Comparison

| Size  | Heapsort | Quicksort |
|------|---------|----------|
| 1000 | 0.00166 | 0.00131  |
| 5000 | 0.01091 | 0.00731  |
| 10000| 0.02341 | 0.01446  |

### Key Insight:
- Quicksort is faster in practice
- Heapsort is more consistent and predictable

---

## 🧪 How to Run

```bash
python test_heapsort.py
python test_pq.py