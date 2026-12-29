def bubble_sort(arr):
    if len(arr)<=1:
        return arr
    n=len(arr)
    for i in range(n-1):
        for j in range(n-1-i):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
num=[1,30,12,32]
print("Bubble Sorted:",bubble_sort(num))