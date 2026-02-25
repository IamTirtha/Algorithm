def binary_search(arr, target):
    """
    Divide and Conquer Binary Search: Searches for target in sorted array.
    Returns index if found, -1 otherwise. O(log n) time.
    """
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = low + (high - low) // 2  # Avoid overflow
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

# Test cases covering all scenarios
test_cases = [
    ([1, 3, 5, 7, 9, 11, 13], 5, "Sorted, found"),
    ([1, 3, 5, 7, 9, 11, 13], 10, "Sorted, not found"),
    ([], 5, "Empty"),
    ([42], 42, "Single, match"),
    ([42], 99, "Single, no match"),
    ([5, 2, 8, 1, 9, 3], 9, "Unsorted (unreliable)"),
    ([1, 3, 3, 5, 7], 3, "Duplicates (sorted)")
]

for arr, target, desc in test_cases:
    result = binary_search(arr, target)
    print(f"{desc}: Target {target} in {arr} -> Index {result}")