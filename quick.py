def quick_sort(arr, low, high):

    if low < high:

        pivot = arr[low]  # Select first element as pivot
        i = low

        for j in range(low + 1, high + 1):

            if arr[j] < pivot:
                i += 1

                # Swap elements in original array
                temp = arr[i]
                arr[i] = arr[j]
                arr[j] = temp

        # Place pivot in correct position
        temp = arr[low]
        arr[low] = arr[i]
        arr[i] = temp

        quick_sort(arr, low, i - 1)
        quick_sort(arr, i + 1, high)


arr = []

n = int(input("Enter number of elements: "))

for i in range(n):
    arr.append(int(input("Enter element: ")))

quick_sort(arr, 0, len(arr) - 1)

print("Sorted Array:", arr)