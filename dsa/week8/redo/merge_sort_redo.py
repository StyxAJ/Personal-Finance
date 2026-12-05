"""
def mergeSort(array):

    size = len(array)
    if size <= 1:
        return array

    middle = size // 2
    leftArray =  [0] * middle
    rightArray = [0] * (size - middle)

    i,j = 0,0 

    for i in range(size):
        if i < middle:
            leftArray[i] = array[i]
        else:
            rightArray[j] = array[i]
            j += 1

    mergeSort(leftArray)
    mergeSort(rightArray)
    merge(leftArray,rightArray,array)
    return array

def merge(leftArray,rightArray,array):
    leftSize = len(leftArray)
    rightSize = len(rightArray)

    i,l,r = 0,0,0

    while (l < leftSize) and (r < rightSize):
        if (leftArray[l] <= rightArray[r]):
            array[i] = leftArray[l]
            i += 1
            l += 1
        else:
            array[i] = rightArray[r]
            i += 1
            r += 1

    while(l < leftSize):
        array[i] = leftArray[l]
        i += 1
        l += 1

    while(r < rightSize):
        array[i] = rightArray[r]
        i += 1
        r += 1

array = [5, 2, 4, 6, 1, 3]
print("Before sorting:", array)
arraySort= mergeSort(array)
print("After sorting:", arraySort)
"""

def merge(left, right):
    result = []
    i, j = 0, 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result

def mergeSort(array):
    if len(array) <= 1:
        return array

    middle = len(array) // 2
    left = mergeSort(array[:middle])
    right = mergeSort(array[middle:])
    return merge(left, right)

array = [5, 2, 4, 6, 1, 3]
print("Before sorting:", array)
arraySort= mergeSort(array)
print("After sorting:", arraySort)

array = []
print("Before sorting:", array)
arraySort= mergeSort(array)
print("After sorting:", arraySort)

array = [1]
print("Before sorting:", array)
arraySort= mergeSort(array)
print("After sorting:", arraySort)

array = [3,1,1,3]
print("Before sorting:", array)
arraySort= mergeSort(array)
print("After sorting:", arraySort)
