theStack = ["","","","",""]
size = 0
pointer = 0

def push(item):
    global pointer, size
    if isFull():
        print("Error: The stack is full.")
        return 
    theStack[pointer] = item
    size = size + 1
    pointer = pointer + 1

def pop():
    global pointer, size
    size = size - 1
    pointer = pointer - 1

def isFull():
    if size == len(theStack):
        return True
    else:
        return False
    
def isEmpty():
    if size == 0:
        return True
    else:
        return False

push("money")
print(theStack)
push("money")
print(theStack)
push("money")
print(theStack)
push("money")
print(theStack)
push("money")
print(theStack)
push("money")

pop()

push("replace old value")
print(theStack)