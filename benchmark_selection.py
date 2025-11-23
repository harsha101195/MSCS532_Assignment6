import random
import time
from selection_algorithms import randomized_select, deterministic_select


def generate_inputs(n: int, distribution: str):
    if distribution == "random":
        return [random.randint(0, n) for _ in range(n)]
    elif distribution == "sorted":
        return list(range(n))
    elif distribution == "reverse":
        return list(range(n, 0, -1))
    else:
        raise ValueError("Unknown distribution")


def time_selection(algorithm, arr, k):
    data = arr.copy()
    start = time.perf_counter()
    value = algorithm(data, k)
    end = time.perf_counter()
    return value, end - start


def main():
    random.seed(42)
    sizes = [10_000, 50_000, 100_000]
    distributions = ["random", "sorted", "reverse"]

    for n in sizes:
        print(f"\nArray size: {n}")
        for dist in distributions:
            print(f"  Distribution: {dist}")
            arr = generate_inputs(n, dist)
            k = n // 2

            _, t_rand = time_selection(randomized_select, arr, k)
            _, t_det = time_selection(deterministic_select, arr, k)

            print(f"    Randomized Quickselect time: {t_rand:.4f} seconds")
            print(f"    Deterministic selection time: {t_det:.4f} seconds")


if __name__ == "__main__":
    main()
