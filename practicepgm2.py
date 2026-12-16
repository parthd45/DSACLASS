def quick_sort(arr):
    # Base condition
    if len(arr) <= 1:
        return arr

    # Select pivot element
    pivot = arr[-1]

    left = []
    right = []

    # Partition the array
    for i in arr[:-1]:
        if i <= pivot:
            left.append(i)
        else:
            right.append(i)

    # Recursive sorting
    return quick_sort(left) + [pivot] + quick_sort(right)


# Main program
arr = [50, 20, 40, 10, 30]

print("Original Array:", arr)
print("Sorted Array:", quick_sort(arr))