def bubble_sort(arr):
    n = len(arr)

    # Traverse the array
    for i in range(n - 1):

        # Compare adjacent elements
        for j in range(n - i - 1):

            # Swap elements
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


# Main program
arr = [50, 20, 40, 10, 30]

print("Original Array:", arr)
print("Sorted Array:", bubble_sort(arr))