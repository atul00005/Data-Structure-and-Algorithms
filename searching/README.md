# Searching in Data Structures and Algorithms (DSA)

## 1. What is Searching?

Searching is one of the fundamental operations in Data Structures and Algorithms (DSA).

Searching is the process of finding a specific element (called a **target** or **key**) from a collection of elements, such as an array, list, or other data structure.

The main purpose of searching is to determine whether an element exists in a collection and, if it exists, find its position or index.

### Real-Life Example

Suppose you have a list of student names:

```python
students = ["Atul", "Aman", "Rohit", "Vikas"]
```

You want to find `"Aman"` in this list.

The searching algorithm checks the elements and finds `"Aman"` at index `2`.

```python
students = ["Atul", "Aman", "Rohit", "Vikas"]

target = "Aman"

if target in students:
    print("Element Found")
else:
    print("Element Not Found")
```

**Output:**
```text
Element Found
```

## 2. Why is Searching Important?

Searching is important because it helps us retrieve information efficiently from large collections of data.

Some real-world applications include:

1. **Google Search:** Finding relevant websites and information.
2. **Contact Applications:** Finding a person's name or phone number.
3. **E-commerce Websites:** Searching for products by name or ID.
4. **Banking Systems:** Finding customer accounts and transaction records.
5. **Databases:** Retrieving records using specific keys.
6. **Operating Systems:** Finding files and directories.

## 3. Types of Searching Algorithms

Searching algorithms are commonly classified into two major categories:

### A. Linear Search (Sequential Search)

Linear Search is the simplest searching algorithm.

It checks each element one by one, starting from the beginning of the collection, until the target element is found or all elements have been checked.

**Example:**

```python
numbers = [10, 20, 30, 40, 50]

target = 30

for i in range(len(numbers)):
    if numbers[i] == target:
        print("Element Found at Index:", i)
        break
```

**Output:**
```text
Element Found at Index: 2
```

**How it works:**

1. Check the first element: 10.
2. Compare 10 with 30. Not equal.
3. Check the second element: 20.
4. Compare 20 with 30. Not equal.
5. Check the third element: 30.
6. Target found at index 2.

**Characteristics:**

- Works on sorted and unsorted data.
- Checks elements one by one.
- Easy to implement.
- Suitable for small datasets.

**Time Complexity:**

| Case | Complexity | Explanation |
|---|---|---|
| Best Case | O(1) | Target found at the first position. |
| Average Case | O(n) | Several elements are checked. |
| Worst Case | O(n) | Target is at the end or not present. |

**Space Complexity:** O(1)

### B. Binary Search

Binary Search is an efficient searching algorithm that repeatedly divides a sorted collection into two halves.

It compares the target element with the middle element and eliminates the half that cannot contain the target.

**Important:** Binary Search requires sorted data.

**Example:**

```python
numbers = [10, 20, 30, 40, 50, 60, 70]

target = 50
```

**How it works:**

1. Find the middle element: 40.
2. Compare 50 with 40.
3. Since 50 is greater than 40, ignore the left half.
4. Find the middle element of the remaining half: 60.
5. Since 50 is smaller than 60, search the left part.
6. Find 50. Target found at index 4.

**Python Implementation:**

```python
numbers = [10, 20, 30, 40, 50, 60, 70]

target = 50

low = 0
high = len(numbers) - 1

while low <= high:

    mid = (low + high) // 2

    if numbers[mid] == target:
        print("Element Found at Index:", mid)
        break

    elif numbers[mid] < target:
        low = mid + 1

    else:
        high = mid - 1
```

**Output:**
```text
Element Found at Index: 4
```

**Characteristics:**

- Requires sorted data.
- Divides the search space into two halves.
- More efficient than Linear Search for large sorted datasets.
- Can be implemented using loops or recursion.

**Time Complexity:**

| Case | Complexity | Explanation |
|---|---|---|
| Best Case | O(1) | Target found at the middle. |
| Average Case | O(log n) | Search space is repeatedly halved. |
| Worst Case | O(log n) | Target is found after multiple divisions or is absent. |

**Space Complexity:**
- Iterative Binary Search: O(1)
- Recursive Binary Search: O(log n) due to the recursion call stack.

## 4. Difference Between Linear Search and Binary Search

| Feature | Linear Search | Binary Search |
|---|---|---|
| Approach | Checks elements one by one | Divides data into halves |
| Data Requirement | Sorted or unsorted | Must be sorted |
| Best Case | O(1) | O(1) |
| Average Case | O(n) | O(log n) |
| Worst Case | O(n) | O(log n) |
| Space (Iterative) | O(1) | O(1) |
| Implementation | Simple | Slightly more complex |
| Suitable For | Small or unsorted data | Large sorted data |

## 5. Other Important Searching Techniques

Apart from Linear Search and Binary Search, there are several other searching techniques worth learning as you progress in DSA.

### 1. Jump Search
- Works on sorted arrays.
- Jumps ahead by fixed block sizes instead of checking every element.
- Performs a Linear Search inside the identified block.
- Time Complexity: O(√n).
- Space Complexity: O(1).

### 2. Interpolation Search
- Works on sorted and approximately uniformly distributed numeric data.
- Estimates the likely position of the target using its value.
- Average Time Complexity: O(log log n) under suitable distribution assumptions.
- Worst Case: O(n).

### 3. Exponential Search
- Works on sorted data.
- Finds a range containing the target by repeatedly doubling the search boundary.
- Then applies Binary Search within that range.
- Time Complexity: O(log n).
- Space Complexity: O(1) for an iterative implementation.

### 4. Hash-Based Searching
- Uses a hash table, such as Python's dictionary or set.
- Finds elements using their keys or hash values.
- Average Search Time: O(1).
- Worst Case: O(n).

### 5. Tree-Based Searching
- Searches for elements in tree data structures.
- Binary Search Trees (BSTs) use comparisons to navigate left or right.
- Average Search Time: O(log n) for a reasonably balanced BST.
- Worst Case: O(n) for a completely skewed BST.

## 6. Searching Algorithms Complexity Summary

| Algorithm | Best Case | Average Case | Worst Case |
|---|---|---|---|
| Linear Search | O(1) | O(n) | O(n) |
| Binary Search | O(1) | O(log n) | O(log n) |
| Jump Search | O(1) | O(√n) | O(√n) |
| Interpolation Search | O(1) | O(log log n)* | O(n) |
| Exponential Search | O(1) | O(log n) | O(log n) |
| Hash-Based Search | O(1)* | O(1)* | O(n) |

*Some complexity values depend on data distribution, hash quality, and implementation assumptions.*

## 7. When Should We Use Which Searching Algorithm?

| Situation | Recommended Algorithm |
|---|---|
| Small collection of elements | Linear Search |
| Unsorted collection | Linear Search |
| Large sorted collection | Binary Search |
| Sorted collection with uniformly distributed values | Interpolation Search |
| Sorted collection with unknown size or unbounded search range | Exponential Search |
| Frequent lookups using unique keys | Hash-Based Search |
| Searching in an ordered tree | Tree-Based Search |

## 8. Learning Roadmap for Searching

To understand searching algorithms properly, learn them in this order:

1. Linear Search
2. Linear Search implementation using Python
3. Find an element and return its index
4. Find the first and last occurrence of an element
5. Binary Search
6. Binary Search implementation using Python
7. First and last occurrence using Binary Search
8. Find the insertion position
9. Jump Search
10. Exponential Search
11. Searching practice problems

## 9. Key Takeaways

- Searching is used to find a particular element in a collection.
- Linear Search checks elements one by one.
- Binary Search repeatedly divides a sorted collection into two halves.
- Binary Search is generally more efficient than Linear Search for large sorted datasets.
- Sorting is a requirement for standard Binary Search.
- Understanding time and space complexity helps us select the right algorithm.

**Conclusion:** Searching is a fundamental DSA concept. Understanding Linear Search and Binary Search provides a strong foundation for solving more advanced searching problems.