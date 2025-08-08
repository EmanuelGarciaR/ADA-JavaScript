def binarySearch(list_elements, element, leftPointer = 0, rightPointer= 0):
    mid = (rightPointer+leftPointer)//2
    if (list_elements[mid] ==  element):
        return True
    if (leftPointer > rightPointer):
        return False
    else:
        if (element > list_elements[mid]):
            leftPointer = mid+1
            return binarySearch(list_elements, element, leftPointer, rightPointer)
        else:
            rightPointer = mid-1
            return binarySearch(list_elements, element, leftPointer, rightPointer)
ejemplo = [1,3,6,8,9,11]
rightPointer= len(ejemplo) - 1
print(binarySearch(ejemplo, 2, rightPointer = rightPointer))