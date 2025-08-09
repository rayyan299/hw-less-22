def myfunction(n):
    # First loop - O(n)
    count_first = 0
    for i in range(0, n + 1):
        count_first += 1
    print(f"First Loop ran {count_first} times | Time Complexity: O(n)")

    # Second loop - O(log n)
    count_second = 0
    j = 1
    while j <= n + 1:
        count_second += 1
        j = j * 2
    print(f"Second Loop ran {count_second} times | Time Complexity: O(log n)")

    # Third loop - O(1)
    count_third = 0
    for i in range(0, 100):
        count_third += 1
    print(f"Third Loop ran {count_third} times | Time Complexity: O(1)")

    # Overall Time Complexity
    print("\nOverall Time Complexity: O(n)")

# Example run
myfunction(10)
