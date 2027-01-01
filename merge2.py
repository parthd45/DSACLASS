count=0
def merge_sort(arr):
    if len(arr)<=1:
        return arr
    global count
    count+=1
    mid=len(arr)//2
    left=merge_sort(arr[:mid])
    right=merge_sort(arr[mid:])
    result=[]
    while len(left)>0 and len(right)>0:
        if left[0]<right[0]:
            result.append(left.pop(0))
        else:
            result.append(right.pop(0))
    return result+left+right
num=[10,23,32,9,1,34]
print("Merge Sorted Array:",merge_sort(num))
print("Partician ho many time:",count)