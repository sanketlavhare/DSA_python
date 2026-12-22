#Sort the following data using Merge Sort algorithm.
# [28, 17, 44, 5, 10, 81, 11]
arr = [28, 17, 44, 5, 10, 81, 11]

def mergesort(arr):

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = mergesort(arr[:mid])
    right = mergesort(arr[mid:])

    return merge(left, right)

def merge(left, right):

    merged = []

    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1

        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])

    return merged

sorted_arr = mergesort(arr)

print("Original Array:", arr)
print("After Merge Sort:", sorted_arr)