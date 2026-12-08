total=0
numbers=[1,2,3,4,5,6]
for i in range (len(numbers)-1,-1,-1):
    print(numbers[i])
    total=total+numbers[i]

print("Total is",total)

average=total/len(numbers)
print(average)