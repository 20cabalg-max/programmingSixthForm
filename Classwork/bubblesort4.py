numbers = [3,8,5,10,9,6]#list
length = len(numbers)

print(numbers)

swap = True
while swap == True:
    swap = False
    for i in range(length-1):
        numberToSwap = numbers[i]
        if numbers[i+1] < numberToSwap:
            numbers[i] = numbers[i+1]
            numbers[i+1] = numberToSwap
            swap = True

print(numbers)