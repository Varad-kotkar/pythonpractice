
"""
Problem 13: Maximum Subarray Sum

Find the maximum sum of any non-empty contiguous subarray.
"""

def maximum_subarray_sum(numbers):
    # TODO 1: Initialize a variable to store the maximum sum.
    max_sum=numbers[0]
    runnning_sum=0
    for num in numbers:
        runnning_sum+=num
        if runnning_sum>max_sum:
            max_sum=runnning_sum
        if runnning_sum<0:
            runnning_sum=0
        
        
    return max_sum




# Test cases
print(maximum_subarray_sum([2, -1, 3, -4, 5]))  # Expected: 5
print(maximum_subarray_sum([-3, -2, -5]))        # Expected: -2
print(maximum_subarray_sum([1, 2, 3, 4]))        # Expected: 10
print(maximum_subarray_sum([-2, 5, -1, 3]))      # Expected: 7
print(maximum_subarray_sum([4]))                 # Expected: 4
