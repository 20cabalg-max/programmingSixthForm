def multiples(table,startnum,endnum,pupilName):
    print("Hi, "+pupilName+"...Here is your times table.")
    for i in range(startnum,endnum+1):
        print(str(startnum)+" x "+str(endnum)+" = "+str(table*i))

print("What is your name?")
name=input()
print("Enter times table, start number and end number.")
number=int(input())
start=int(input())
end=int(input())
multiples(number,start,end,name)