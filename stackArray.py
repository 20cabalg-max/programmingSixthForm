stack = ["", "", "", "", ""]
size=0
top=0
def push(item):
    stack[top] = item
    top=top+1
item = input("Enter the item you want in stack.")    
print(stack)

def pop():
    stack[top] = None
    size = size - 1
    top = top - 1

