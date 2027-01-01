# DSA

Implementation of basic data structures and algorithms in C++/Python.

## Data Structures

- [Stack](data_structures\linear\stack.py)
    * Time Complexity:
        + Insertion: O(1) Amortized
        + Removal: O(1) Amortized
        + Access Top Element: O(1)
    * Space Complexity: O(n)

- [Linked List](data_structures\linear\linked_list.py)
    * Time Complexity:
        + Insertion: O(1) at the beginning; O(n) elsewhere
        + Deletion: O(1) at the beginning; O(n) elsewhere
        + Update: O(1) at the beginning; O(n) elsewhere
        + Access/Look-up: O(1) at the beginning; O(n) elsewhere
        + Search: O(n)
        + Traversal: O(n)

## Algorithms

### Searching

- Linear Search
    * [C++ Implementation](./algorithms/searching/linear_search.cpp)
    * [Python Implementation](./algorithms/searching/linear_search.py)
    * Time Complexity:
        + Best: O(1)
        + Average: O(n)
        + Worst: O(n)
    * Space Complexity: O(1)

- Binary Search
    * [C++ Implementation](./algorithms/searching/binary_search.cpp)
    * [Python Implementation](./algorithms/searching/binary_search.py)
    * Time Complexity:
        + Best: O(1)
        + Average: O(log n)
        + Worst: O(log n)
    * Space Complexity: O(1)
    * Prerequisite: Input must be sorted.

### Sorting

- [Bubble Sort]
    * [C++ Implementation](./algorithms/sorting/bubble_sort.cpp)
    * [Python Implementation](./algorithms/sorting/bubble_sort.py)
    * Time Complexity:
        + Best: O(n) w/ early stopping, O(n²) otherwise
        + Average: O(n²)
        + Worst: O(n²)
    * Space Complexity: O(1)

- [Merge Sort](./algorithms/sorting/merge_sort.cpp)
    * Time Complexity:
        + Best: O(n log n)
        + Average: O(n log n)
        + Worst: O(n log n)
    * Space Complexity: O(n)

    The recursive version of merge sort additionally uses O(log n) call-stack space but overall it works out to be O(n).

## Data Structures

## Useful Resources

- [Data Structures and Algorithms Roadmap](https://roadmap.sh/datastructures-and-algorithms)
- [Learn Data Structures and Algorithms](https://www.programiz.com/dsa)
- [Learn C++](https://www.learncpp.com/)
- [Time & Space Complexities of Common Data Structures & Algorithms](https://www.bigocheatsheet.com/)

## Compiling/Running Programs

### C++

```bash
g++ -std=c++20 -O3 -Wall -Wextra -Wpedantic program.cpp -o program.out
./program.out <cli-arguments>
```

### Python

```bash
python3 program.py <cli-arguments>
```