def shortest_subarray_sum_ge_k(nums, target):
    running_sum=0
    left=0
    best_len=len(nums)+1
    for right in range(len(nums)):
        running_sum+=nums[right]
        while running_sum>=target:
            # running_sum-=nums[left]
            # left+=1
            if right-left+1<best_len:
                best_len=right-left+1
            running_sum-=nums[left]
            left+=1
    return best_len if best_len!=len(nums)+1 else 0

# Test cases
print(shortest_subarray_sum_ge_k([2, 3, 1, 5, 4], 10))  # 2 ([5,4] or [3,1,5,4]? -> [5,4]=9 no, [3,1,5,4]=13 len=4, [5,4]=9 no... wait)
print(shortest_subarray_sum_ge_k([1, 2, 3, 4, 5], 11))  # 3 ([3,4,5]=12)
print(shortest_subarray_sum_ge_k([5, 5, 5], 15))        # 3
print(shortest_subarray_sum_ge_k([1, 1, 1, 1], 3))      # 3
print(shortest_subarray_sum_ge_k([10, 20, 30], 25))     # 2 ([10,20]=30)
