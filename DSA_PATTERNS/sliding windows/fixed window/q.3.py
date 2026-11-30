def window_averages(arr, k):
    result=[]
    running_sum=sum(arr[:k])
    result.append(running_sum/k)
    for i in range(k,len(arr)):
        running_sum-=arr[i-k]
        running_sum+=arr[i]
        result.append(running_sum/k)
    return result

# Test cases
print(window_averages([1, 3, 2, 5, 4], 3))   # [2.0, 10/3, 11/3]
print(window_averages([4, 2, 1, 7, 8], 2))   # [3.0, 1.5, 4.0, 7.5]
