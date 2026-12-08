file  = open("nameNewLine.txt", "w")

for i in range(1,11):
    name = input("Enter your name.")
    file.write(name+"\n")


#part b


names = []
for i in range(len("nameNewLine.txt")):
    names = i
print(names)




file.close()