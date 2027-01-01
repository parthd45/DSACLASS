def binary_search(arr,target):
    low=0
    high=len(arr)//2
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==target:
            return mid
        elif arr[mid]<target:
            low=mid+1
        else:
            high=mid-1
    return -1
num=[10,12,13,14]
print("BInary Search:",binary_search(num,13))