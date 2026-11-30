def max_subarray(numbers):
    """
    Return the contiguous subarray with the maximum sum.
    
    Args:
        numbers: List[int] - non-empty list of integers
    
    Returns:
        List[int] - the subarray (slice of original) with max sum
    """
    # TODO: Track running_sum, max_sum
    # TODO: Track current_start, best_start, best_end
    # TODO: When running_sum < 0, reset running_sum AND current_start
    # TODO: When running_sum > max_sum, update max_sum AND best_start, best_end
    # TODO: Return numbers[best_start : best_end + 1]
    running_sum=0
    max_sum=numbers[0]
    current_start=0
    best_start=0
    best_end=0

    for i, num in enumerate(numbers): 
        running_sum+=num
        if running_sum>max_sum:
            max_sum=running_sum
            best_start=current_start
            best_end=i
        if running_sum<0:
            running_sum=0
            current_start=i+1

    return numbers[best_start : best_end + 1]
        


# Test cases
print(max_subarray([2, -1, 3, -4, 5]))     # [2, -1, 3, -4, 5]
print(max_subarray([-2, 5, -1, 3]))        # [5, -1, 3]
print(max_subarray([-3, -2, -5]))          # [-2]
print(max_subarray([1, 2, 3, 4]))          # [1, 2, 3, 4]
print(max_subarray([4]))                   # [4]
print(max_subarray([-1, 2, 3, -4, 5]))     # [2, 3, -4, 5] or [2, 3] (both sum=5)
