count=0
def merge_sort(arr):
    if len(arr) <= 1:  # if array is less than or equal to 1 
        return arr
    global count
    count += 1 
    mid = len(arr) // 2  # Find middle
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])

    return merge(left_half, right_half)  # Merge both halves


def merge(left, right):
    result = []
    i = j = 0

    # Compare and merge elements
    while i < len(left) and j < len(right):

        if left[i] <= right[j]:
            result.append(left[i])
            i += 1

        else:
            result.append(right[j])
            j += 1

    # Add remaining left elements
    while i < len(left):
        result.append(left[i])
        i += 1

    # Add remaining right elements
    while j < len(right):
        result.append(right[j])
        j += 1

    return result


arr = [28, 17, 44, 5, 10, 81, 11]

sorted_arr = merge_sort(arr)

print("Sorted array:", sorted_arr)
print("Total partitions:", count)