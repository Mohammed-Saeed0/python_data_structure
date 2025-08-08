# the most famous algorithm that used in sorting

grades = [20, 5, 6, -3, 10, 25, 21, 17] # => [-3, 5, 6, 10, 17, 20, 21, 25]
print(grades)

# bubble sort algorithm
# 1) length for the array
length = len(grades)
# 2) loop on elements in array
for index in range(0, length - 1):
    for compare in range(0, length - index - 1):
        first = grades[compare]
        second = grades[compare + 1]
        if first > second:
            grades[compare] = second
            grades[compare + 1] = first

print(grades)
print("the highest grade is : " + str(grades[-1]))
print("the lowest grade is : " + str(grades[0]))