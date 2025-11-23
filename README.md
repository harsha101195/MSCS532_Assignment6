# Assignment 6 - Medians, Order Statistics, and Elementary Data Structures

This repository contains reference Python code for:

1. **Selection algorithms**
   - `randomized_select`: Quickselect with a randomized pivot.
   - `deterministic_select`: Median of Medians based worst case linear time selection.

2. **Elementary data structures**
   - `ArrayStructure` and `MatrixStructure`
   - `StackArray` and `QueueArray`
   - `SinglyLinkedList` and `TreeNode`

## Files

- `selection_algorithms.py` - Deterministic and randomized selection implementations.
- `data_structures.py` - Implementations of arrays, stacks, queues, linked lists, and a simple rooted tree.
- `benchmark_selection.py` - Script that compares the running time of deterministic and randomized selection on several input sizes and distributions.

## How to run

From the directory that contains these files, run:

```bash
python benchmark_selection.py
```

This will print timing information for both selection algorithms on random, sorted, and reverse sorted inputs of different sizes.

