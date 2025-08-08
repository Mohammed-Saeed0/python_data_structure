# linear search : O(n) 
    # بيبحث في القيم بالترتيب من اول قيمه لاخر قيمه
    # best case is O(1)
    # worst case is O(length)
# binary search : O(log n)
    # بيبحث في القيم من المنتصف
    # must be sorted
    # كفاءته افضل
    # مش مناسب لكل الحالات لان شرطه انها تكون مترتبه

def binarySearch(array, search, lowIndex, highIndex):
    while lowIndex <= highIndex:

        mid = lowIndex + (highIndex - lowIndex) // 2 # floor() بتقرب لاقل قيمه موجب 3.2 => 3

        if array[mid] == search:
            return mid
        elif array[mid] < search:
            lowIndex = mid + 1
        else:
            highIndex = mid - 1
    return -1


grades = [10, 20, 5, 7, 21, 13, 16, 2, 18, 22, 4]
search = 555

result = binarySearch(grades, search, 0, len(grades) - 1)
if result == -1:
    print("Not found")
else:
    print("found")

