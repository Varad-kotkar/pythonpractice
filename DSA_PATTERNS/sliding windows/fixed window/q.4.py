def count_windows_ge_target(arr, k, target):
    count=0
    running_sum=sum(arr[:k])
    if running_sum>=target:
        count+=1
    for i in range(k,len(arr)):
        running_sum-=arr[i-k]
        running_sum+=arr[i]
        if running_sum>=target:
            count+=1

    return count
    
# Test cases
print(count_windows_ge_target([1, 3, 2, 5, 4], 3, 10))   # 2  ([3,2,5]=10, [2,5,4]=11)
print(count_windows_ge_target([4, 2, 1, 7, 8], 2, 9))    # 2  ([2,7]=9, [7,8]=15)
print(count_windows_ge_target([1, 1, 1, 1], 2, 3))       # 0
