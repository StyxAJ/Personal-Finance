def quicksort(array):
    if len(array) <= 1:
        return array

    pivot = array[len(array) // 2]
    left = [x for x in array if x < pivot]
    middle = [x for x in array if x == pivot]
    right = [x for x in array if x > pivot]

    return quicksort(left) + middle + quicksort(right)


array = [5, 2, 4, 6, 1, 3]
print("Before sorting:", array)
arraySort= quicksort(array)
print("After sorting:", arraySort)