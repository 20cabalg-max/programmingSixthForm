mixList = [12,7,9,10,2,5]
lengthList = len(mixList)
swap = 0

for i in range(1,lengthList - swap):
    itemsToInsert = mixList[i]
    position = i - 1

    while position >= 0 and mixList[position] > itemsToInsert:
        mixList[position + 1] = mixList[position]
        position = position - 1

    mixList[position + 1] = itemsToInsert
    swap = swap + 1

print(mixList)