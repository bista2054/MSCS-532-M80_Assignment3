import random
import time
import matplotlib.pyplot as plt
from typing import List, Callable

# -------------------------
# Quicksort Implementations
# -------------------------

def randomized_quicksort(arr: List[int]) -> List[int]:
    """Implementing randomized quicksort (not in-place)"""
    if len(arr) <= 1:  # Handling base case
        return arr

    pivot_idx = random.randint(0, len(arr) - 1)  # Choosing random pivot
    pivot = arr[pivot_idx]

    # Partitioning into left, middle, right
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    # Recursively sorting left and right, then combining
    return randomized_quicksort(left) + middle + randomized_quicksort(right)


def deterministic_quicksort(arr: List[int]) -> List[int]:
    """Implementing deterministic quicksort using first element as pivot"""
    if len(arr) <= 1:  # Handling base case
        return arr

    pivot = arr[0]  # Choosing first element as pivot

    # Partitioning into left, middle, right
    left = [x for x in arr[1:] if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr[1:] if x > pivot]

    # Recursively sorting left and right, then combining
    return deterministic_quicksort(left) + middle + deterministic_quicksort(right)


# Implementing in-place versions for better performance
def in_place_randomized_quicksort(arr: List[int], low: int = 0, high: int = None) -> None:
    """Performing in-place randomized quicksort"""
    if high is None:
        high = len(arr) - 1

    if low < high:
        pivot_idx = randomized_partition(arr, low, high)  # Partitioning array
        in_place_randomized_quicksort(arr, low, pivot_idx - 1)  # Sorting left part
        in_place_randomized_quicksort(arr, pivot_idx + 1, high)  # Sorting right part


def in_place_deterministic_quicksort(arr: List[int], low: int = 0, high: int = None) -> None:
    """Performing in-place deterministic quicksort using middle pivot to avoid recursion errors"""
    if high is None:
        high = len(arr) - 1

    if low < high:
        pivot_idx = deterministic_partition(arr, low, high)  # Partitioning array
        in_place_deterministic_quicksort(arr, low, pivot_idx - 1)  # Sorting left part
        in_place_deterministic_quicksort(arr, pivot_idx + 1, high)  # Sorting right part


# -------------------------
# Partition Functions
# -------------------------

def randomized_partition(arr: List[int], low: int, high: int) -> int:
    """Partitioning array using random pivot (in-place)"""
    pivot_idx = random.randint(low, high)  # Choosing random pivot
    arr[pivot_idx], arr[high] = arr[high], arr[pivot_idx]  # Swapping pivot to end
    pivot = arr[high]
    i = low - 1

    # Moving elements smaller than pivot to left
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]  # Swapping elements

    arr[i + 1], arr[high] = arr[high], arr[i + 1]  # Placing pivot in correct position
    return i + 1


def deterministic_partition(arr: List[int], low: int, high: int) -> int:
    """Partitioning array using middle element as pivot (in-place)"""
    mid = (low + high) // 2
    arr[low], arr[mid] = arr[mid], arr[low]  # Swapping middle element to start
    pivot = arr[low]

    left = low + 1
    right = high
    done = False

    while not done:
        while left <= right and arr[left] <= pivot:  # Moving left pointer
            left += 1
        while right >= left and arr[right] >= pivot:  # Moving right pointer
            right -= 1
        if right < left:
            done = True
        else:
            arr[left], arr[right] = arr[right], arr[left]  # Swapping out-of-place elements

    arr[low], arr[right] = arr[right], arr[low]  # Placing pivot in correct position
    return right


# -------------------------
# Test Case Generation
# -------------------------

def generate_test_cases(size: int) -> dict:
    """Generating different types of arrays for testing"""
    return {
        'random': [random.randint(0, size * 10) for _ in range(size)],  # Generating random array
        'sorted': list(range(size)),  # Generating sorted array
        'reverse_sorted': list(range(size, 0, -1)),  # Generating reverse sorted array
        'repeated_elements': [random.choice([1, 2, 3]) for _ in range(size)]  # Generating array with repeated elements
    }


def measure_performance(algorithm: Callable, arr: List[int]) -> float:
    """Measuring execution time of a sorting algorithm"""
    test_arr = arr.copy()  # Copying array to avoid modifying original
    start_time = time.time()  # Starting timer
    algorithm(test_arr)  # Running sorting algorithm
    end_time = time.time()  # Ending timer
    return end_time - start_time  # Calculating elapsed time


# -------------------------
# Run Comparison
# -------------------------

def run_comparison(max_size: int = 2000, step: int = 100):
    """Running performance comparison for different array sizes"""
    sizes = list(range(100, max_size + 1, step))  # Generating list of sizes
    results = {
        'randomized': {'random': [], 'sorted': [], 'reverse_sorted': [], 'repeated_elements': []},
        'deterministic': {'random': [], 'sorted': [], 'reverse_sorted': [], 'repeated_elements': []}
    }

    for size in sizes:
        print(f"Testing size: {size}")
        test_cases = generate_test_cases(size)  # Generating test arrays

        for case_type, test_arr in test_cases.items():
            # Measuring randomized quicksort
            time_randomized = measure_performance(in_place_randomized_quicksort, test_arr)
            results['randomized'][case_type].append(time_randomized)

            # Measuring deterministic quicksort
            time_deterministic = measure_performance(in_place_deterministic_quicksort, test_arr)
            results['deterministic'][case_type].append(time_deterministic)

    return sizes, results


# -------------------------
# Plotting the Results
# -------------------------

def plot_results(sizes, results):
    """Plotting performance comparison of both algorithms"""
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    case_types = ['random', 'sorted', 'reverse_sorted', 'repeated_elements']
    titles = ['Random Arrays', 'Sorted Arrays', 'Reverse Sorted Arrays', 'Arrays with Repeated Elements']

    for i, (case_type, title) in enumerate(zip(case_types, titles)):
        row, col = i // 2, i % 2
        ax = axes[row, col]
        ax.plot(sizes, results['randomized'][case_type], 'b-', label='Randomized Quicksort', linewidth=2)
        ax.plot(sizes, results['deterministic'][case_type], 'r-', label='Deterministic Quicksort', linewidth=2)
        ax.set_xlabel('Array Size')
        ax.set_ylabel('Time (seconds)')
        ax.set_title(title)
        ax.legend()
        ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig('quicksort_comparison.png', dpi=300, bbox_inches='tight')
    plt.show()


# -------------------------
# Main Execution
# -------------------------

if __name__ == "__main__":
    sizes, results = run_comparison(max_size=2000, step=100)

    # Printing results to console
    case_types = ['random', 'sorted', 'reverse_sorted', 'repeated_elements']
    print("\n=== Quicksort Performance Results ===\n")
    for case_type in case_types:
        print(f"--- {case_type.replace('_', ' ').title()} ---")
        print("Size\tRandomized\tDeterministic")
        for i, size in enumerate(sizes):
            rand_time = results['randomized'][case_type][i]
            det_time = results['deterministic'][case_type][i]
            print(f"{size}\t{rand_time:.6f}\t{det_time:.6f}")
        print()

    plot_results(sizes, results)