#unordered list needed
#you go through the list the first time and then as you go through it you swap the values next to each other if needed
#you repeat this cycle 

numbers = [6,1,3,8,2,9,10]

def insertionSort(a_list):
    for j in range(1,len(a_list)):#
        nextItem = a_list[j]#
        i = j - 1
        while i >= 0 and a_list[i] > nextItem:
            a_list[i+1] = a_list[i]
            i = i - 1
        a_list[i + 1] = nextItem

insertionSort(numbers)
print(numbers)