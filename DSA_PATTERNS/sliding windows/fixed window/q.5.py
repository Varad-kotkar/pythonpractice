def max_sum_subarray_k_window(arr, k):
    """
    Return the subarray (list) of length window_size with maximum sum.
    """
    # TODO: Track running_sum, max_sum
    # TODO: Track best_start index
    # TODO: Slide and update
    # TODO: Return nums[best_start : best_start + window_size]
    running_sum=sum(arr[:k])
    maximum=running_sum
    best_start=0
    
    for i in range(k,len(arr)):
        running_sum-=arr[i-k]
        running_sum+=arr[i]
        

        if running_sum>maximum:
            maximum=running_sum
            best_start=i-k+1
    return arr[best_start:best_start+k]
    


# Test cases
print(max_sum_subarray_k_window([1, 3, 2, 5, 4], 3))   # [2, 5, 4]
print(max_sum_subarray_k_window([4, 2, 1, 7, 8], 2))   # [7, 8]
print(max_sum_subarray_k_window([-1, -2, -3, -4], 2))  # [-1, -2]
print(max_sum_subarray_k_window([5, 1, 3], 3))         # [5, 1, 3]
