def two_sum_sorted(arr, target):
    left = 0
    right = len(arr) - 1
    
    while left < right:
        if arr[left]+arr[right]>target:
            right-=1
        elif arr[left]+arr[right]<target:
            left+=1
        else:
            return [left,right]

        
    
    return []


# Test cases
print(two_sum_sorted([1,2,3,4,5], 8))    # [2, 4]
print(two_sum_sorted([1,3,5,7], 10))     # [1, 3]
print(two_sum_sorted([2,4,6,8], 5))      # []
print(two_sum_sorted([-3,-1,0,2,4], 1))  # [1, 4]
print(two_sum_sorted([1,2], 3))          # [0, 1]