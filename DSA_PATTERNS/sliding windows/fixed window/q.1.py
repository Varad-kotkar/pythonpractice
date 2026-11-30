def max_sum_subarray_k(arr, k):
    running_sum=sum(arr[:k])
    maximum=running_sum
    
    for i in range(k,len(arr)):
        running_sum-=arr[i-k]
        running_sum+=arr[i]
        

        if running_sum>maximum:
            maximum=running_sum
    return maximum






# Test cases
print(max_sum_subarray_k([1, 3, 2, 5, 4], 3))   # 11
print(max_sum_subarray_k([4, 2, 1, 7, 8], 2))   # 15
print(max_sum_subarray_k([5, 5, 5], 3))         # 15
print(max_sum_subarray_k([1, 2, 3, 4, 5], 1))   # 5
print(max_sum_subarray_k([-1, -2, -3, -4], 2))  # -3
