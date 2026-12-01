def longest_subarray_sum_le_k(nums, target):
    left = 0
    running_sum = 0
    best_len = 0
    
    for right in range(len(nums)):
        running_sum+=nums[right]
        while running_sum>target:
            running_sum-=nums[left]
            left+=1
        if right-left+1 >best_len:
            best_len=right-left+1
    
    return best_len


# Test cases
print(longest_subarray_sum_le_k([2, 3, 1, 5, 4], 10))  # 3
print(longest_subarray_sum_le_k([1, 2, 3, 4, 5], 7))   # 3 ([1,2,3] or [2,3] or [3,4])
print(longest_subarray_sum_le_k([5, 5, 5], 4))         # 0 (no valid subarray)
print(longest_subarray_sum_le_k([1, 1, 1, 1], 10))     # 4
print(longest_subarray_sum_le_k([10, 20, 30], 15))     # 1 ([10])
