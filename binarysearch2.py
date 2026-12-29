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
num=[8,10,12,14]
print("Binary Search Element:",binary_search(num,12))