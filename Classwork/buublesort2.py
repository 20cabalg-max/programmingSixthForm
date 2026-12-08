numbers = [6,9,3,7,8,2,1,10]
swapped = True
pass_number = 1
while swapped == True:
    swapped = False

    for i in range(len(numbers) - pass_number):
        if numbers[i] > numbers[i+1]:
            temp = numbers[i]
            numbers[i] = numbers[i+1]
            numbers[i+1] = temp
            swapped = True
    pass_number = pass_number+1
    print(numbers)