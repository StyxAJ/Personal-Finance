def binarySearch(array, target):
    left = 0
    right = len(array) - 1

    while left <= right:
        mid = left + (right - left) // 2 # we are doing so that mid is between left & right and not based on array length
        if array[mid] == target:
            return mid
        elif array[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1

array = [-1,0,3,5,9,12]
arraySearch= binarySearch(array, 9)
print("Index of target:", arraySearch)

array = [-1,0,3,5,9,12]
arraySearch= binarySearch(array, 2)
print("Index of target:", arraySearch)