
def linearSearch(array, query):  # query is the value that you search about it
    # linear search
    for index in range(0, len(array)):
        if array[index] == query:
            return index
    return -1
    

grades = [3, 5, 10, 12, 7]
search = 112

result = linearSearch(grades, search)

if result == -1:
    print("Not found")
else:
    print("found")



