def fib(n):
    if n<=1:
        return n
    else:
        return fib(n-1)+fib(n-2)
    
def fibonacci2(n):
    fibNumbers = [0,1]
    for i in range(2,n+1):
        fibNumbers.append(fibNumbers[i-1]+fibNumbers[i-2])
    return fibNumbers[n]
    
import time

start=time.time()
print(fib(10))
end=time.time()

total=end-start
print(total)


start=time.time()
print(fibonacci2(10))
end=time.time()

total=end-start
print(total)
