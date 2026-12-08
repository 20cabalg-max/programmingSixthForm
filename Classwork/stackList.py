stack = []

def push(item):
    stack.append(item)

def pop():
    print(stack.pop())

def height():
    return len(stack)

word=input("Enter the word you want to be put into stack.")
for i in range(len(word)):
    push(word[i])

palindrome = True
for i in range(len(word)):
    if word[i] != pop():
        palindrome = False

if palindrome:
    print("Not a plalindrome")
else:
    print("A palindrome")