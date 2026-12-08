def sumOfEven(n):
    if n!=0:
        n=n+sumOfEven(n-2)
    return n
    
print(sumOfEven(10))