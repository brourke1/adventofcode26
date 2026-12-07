nums = []

with open("input.txt", "r") as file:
    lines = [line.rstrip() for line in file]

#use dict to store frequency of each value
dict = {}
for i in lines:
    if i in dict:
        dict[i] += 1
    else:
        dict[i] = 1


list = list(dict.items())

# bubble sort
for i in range(len(list)):
    swapped = False

    for j in range(len(list)-i - 1):
        currValue = list[j][1]
        nextValue = list[j+1][1]

        if currValue > nextValue:
            list[j], list[j+1] = list[j+1], list[j]
            swapped = True
    if swapped == False:
            break


print(list)