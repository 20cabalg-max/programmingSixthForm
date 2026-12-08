q = []
maxSize=10
size=0

def enqueue(item):
    global size
    q.append(item)
    size=size+1

def dequeue():
    global size
    q.remove[0]
    size=size-1

def isFull():
    



enqueue(1)
enqueue(4)
enqueue(7)
enqueue(9)
enqueue(10)


print(q)
print(size)
