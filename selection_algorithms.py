import random
from typing import List, Any

def randomized_select(arr: List[Any], k: int) -> Any:
    """
    Randomized Quickselect.
    Returns the k-th smallest element (0-based index) in expected linear time.
    This function modifies the input list in place.
    """
    if not 0 <= k < len(arr):
        raise IndexError("k is out of bounds")

    left, right = 0, len(arr) - 1

    while True:
        if left == right:
            return arr[left]

        pivot_index = random.randint(left, right)
        pivot_index = partition(arr, left, right, pivot_index)

        if k == pivot_index:
            return arr[k]
        elif k < pivot_index:
            right = pivot_index - 1
        else:
            left = pivot_index + 1

def deterministic_select(arr: List[Any], k: int) -> Any:
    """
    Deterministic linear time selection using the Median of Medians pivot.
    Returns the k-th smallest element (0-based index).
    This function modifies the input list in place.
    """
    if not 0 <= k < len(arr):
        raise IndexError("k is out of bounds")

    left, right = 0, len(arr) - 1

    while True:
        if left == right:
            return arr[left]

        pivot_index = median_of_medians_pivot(arr, left, right)
        pivot_index = partition(arr, left, right, pivot_index)

        if k == pivot_index:
            return arr[k]
        elif k < pivot_index:
            right = pivot_index - 1
        else:
            left = pivot_index + 1


"""
The fuctions below are helper functions for above two selection algorithms
"""

def partition(arr: List[Any], left: int, right: int, pivot_index: int) -> int:
    pivot_value = arr[pivot_index]
    arr[pivot_index], arr[right] = arr[right], arr[pivot_index]
    store_index = left
    for i in range(left, right):
        if arr[i] < pivot_value:
            arr[store_index], arr[i] = arr[i], arr[store_index]
            store_index += 1
    arr[right], arr[store_index] = arr[store_index], arr[right]
    return store_index

def median_of_five(arr: List[Any], left: int) -> Any:
    sub = arr[left:left + 5]
    sub.sort()
    return sub[len(sub) // 2]


def median_of_medians_pivot(arr: List[Any], left: int, right: int) -> int:
    n = right - left + 1
    if n <= 5:
        sub = arr[left:right + 1]
        sub.sort()
        median_value = sub[n // 2]
        for i in range(left, right + 1):
            if arr[i] == median_value:
                return i

    medians = []
    for i in range(left, right + 1, 5):
        medians.append(median_of_five(arr, i))

    median_of_medians = deterministic_select(medians.copy(), len(medians) // 2)

    for i in range(left, right + 1):
        if arr[i] == median_of_medians:
            return i

    return (left + right) // 2



