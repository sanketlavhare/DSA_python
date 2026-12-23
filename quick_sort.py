
#Write a program to accept array elements from user and write a quick sort function to sort the
# array elements.
arr = list(map(int, input("Enter elements: ").split()))

def quicksort(arr, low=0, high=None):

    if high is None:
        high = len(arr) - 1

    if low < high:

        pivot_index = partition(arr, low, high)

        quicksort(arr, low, pivot_index - 1)

        quicksort(arr, pivot_index + 1, high)

    return arr

def partition(arr, low, high):

    pivot = arr[high]

    i = low - 1

    for j in range(low, high):

        if arr[j] <= pivot:

            i += 1

            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1

sorted_arr = quicksort(arr)

print("Sorted array:", sorted_arr)