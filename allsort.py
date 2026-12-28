# 1. Bubble Sort
def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]


# 2. Selection Sort
def selection_sort(arr):
    n = len(arr)

    for i in range(n):
        min_index = i

        for j in range(i+1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]


# 3. Insertion Sort
def insertion_sort(arr):
    n = len(arr)

    for i in range(1, n):
        key = arr[i]
        j = i-1

        while j >= 0 and arr[j] > key:
            arr[j+1] = arr[j]
            j -= 1

        arr[j+1] = key


# 4. Quick Sort
def quick_sort(arr, low, high):

    if low < high:

        pivot = arr[high]
        i = low-1

        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]

        arr[i+1], arr[high] = arr[high], arr[i+1]

        p = i+1

        quick_sort(arr, low, p-1)
        quick_sort(arr, p+1, high)


# 5. Merge Sort
def merge_sort(arr):

    if len(arr) <= 1:
        return arr

    mid = len(arr)//2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    result = []
    i = j = 0

    while i < len(left) and j < len(right):

        if left[i] <= right[j]:
            result.append(left[i])
            i += 1

        else:
            result.append(right[j])
            j += 1

    while i < len(left):
        result.append(left[i])
        i += 1

    while j < len(right):
        result.append(right[j])
        j += 1

    return result


# Main Program
arr = []

n = int(input("Enter number of elements: "))

for i in range(n):
    num = int(input("Enter element: "))
    arr.append(num)

while True:

    print("\n----- SORTING MENU -----")
    print("1. Bubble Sort")
    print("2. Selection Sort")
    print("3. Insertion Sort")
    print("4. Quick Sort")
    print("5. Merge Sort")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    a = arr.copy()

    print("Original Array:", arr)

    if choice == 1:
        bubble_sort(a)
        print("Bubble Sort:", a)

    elif choice == 2:
        selection_sort(a)
        print("Selection Sort:", a)

    elif choice == 3:
        insertion_sort(a)
        print("Insertion Sort:", a)

    elif choice == 4:
        low = 0
        high = len(a)-1
        quick_sort(a, low, high)
        print("Quick Sort:", a)

    elif choice == 5:
        a = merge_sort(a)
        print("Merge Sort:", a)

    elif choice == 6:
        print("Program Ended")
        break

    else:
        print("Invalid Choice")