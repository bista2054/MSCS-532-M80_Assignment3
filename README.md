# MSCS-532-M80_Assignment3

### This repository contains implementations for **Randomized Quicksort** and **Hash Table with Chaining** to analyze algorithm efficiency and scalability.

## Summary of Findings

### Randomized Quicksort Analysis:
- **Performance Comparison**: Both randomized and deterministic quicksort implementations demonstrated O(n log n) scaling in practice, consistent with theoretical expectations
- **Randomized Advantages**: Randomized quicksort provided theoretical robustness by ensuring average-case O(n log n) complexity regardless of input distribution, preventing worst-case O(n²) scenarios
- **Empirical Results**: Deterministic quicksort (with middle-pivot optimization) consistently outperformed the randomized version in empirical tests due to lower pivot selection overhead
- **Input Sensitivity**: Arrays with repeated elements showed the largest performance gap, with randomized quicksort being ~55% slower than deterministic for n=2000, revealing inefficiencies in randomized pivot selection with duplicates
- **Practical Recommendation**: For predictable input patterns, deterministic quicksort is preferable, while randomized version offers better reliability for unknown input distributions

### Hash Table with Chaining:
- **Efficiency**: The implementation maintained O(1) average-case performance for insert, search, and delete operations through proper load factor management
- **Load Factor Impact**: Performance closely followed O(1 + α) complexity where α is the load factor, with optimal performance at α < 1
- **Dynamic Optimization**: Automatic resizing when load factor exceeded 0.75 ensured consistent performance by keeping chains short and minimizing collisions
- **Practical Demonstration**: Successfully handled insertions, searches, and deletions while maintaining load factor at 0.60, demonstrating efficient collision resolution through chaining

## Steps to run the code
```bash
# 1. Clone the repository
git clone https://github.com/bista2054/MSCS-532-M80_Assignment3.git
cd MSCS-532-M80_Assignment3

# 2. Ensure Python is installed
# Check Python version
python --version
# If not installed, download from https://www.python.org/

# 3. Install required dependencies
pip install matplotlib

# 4. Run the code
python randomized_quicksort.py      # Executes the Randomized Quicksort implementation and analyzes its performance
python hashing_chaning.py          # Executes the Hash Table with Chaining implementation and evaluates its efficiency
---