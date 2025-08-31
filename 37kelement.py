def k_largest_sort(nums, k):
    nums.sort(reverse=True)
    return nums[:k]

# Example usage:
nums = [1, 23, 12, 9, 30, 2, 50]
k = 3
print(k_largest_sort(nums, k))  # Output: [50, 30, 23]
