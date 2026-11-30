def min_sum_subarray_k(arr, k):
    running_sum=sum(arr[:k])
    mininum=running_sum
    for i in range(k,len(arr)):
        running_sum-=arr[i-k]
        running_sum+=arr[i]
        if running_sum<mininum:
            mininum=running_sum
    return mininum
# Test cases
print(min_sum_subarray_k([1, 3, 2, 5, 4], 3))   # 6  ([1,3,2])
print(min_sum_subarray_k([4, 2, 1, 7, 8], 2))   # 3  ([2,1])
print(min_sum_subarray_k([-1, -2, -3, -4], 2))  # -7 ([-3,-4])