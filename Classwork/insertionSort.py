unorderedList = [10,2,5,3,7,21]

numberOfItems = len(unorderedList)
for i in range(1, numberOfItems):
    itemsToInsert = unorderedList[i]
    position = i - 1

    while position >= 0 and unorderedList[position] > itemsToInsert:
        unorderedList[position + 1] = unorderedList[position]
        position = position -1
    unorderedList[position + 1 ] = itemsToInsert


print(unorderedList)