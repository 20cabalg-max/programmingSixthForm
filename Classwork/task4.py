print("1. Reset all spaces in the car park to 'empty'")
print("2. Park a car")
print("3. Remove a car.")
print("4. Display the car park grid.")
print("5. Quit\n")
option = input("Enter your choice: ")
while option !="5":
    if option == "1":
        emptyCarPark(park)
    elif option =="2":
        parkACar(carPark)
    elif option =="3":
        removeACar(carPark)
    elif option =="4":
        displayCarParkGrid(carPark)
    else:
        option=input("Invalid choice. Pick again.")
    print("1. Reset all spaces in the car park to 'empty'")
    print("2. Park a car")
    print("3. Remove a car.")
    print("4. Display the car park grid.")
    print("5. Quit\n")
    option=input("Enter your choice: ")
print("Goodbye.")

park=[
        [1,2,3,4,5,6],
        [1,2,3,4,5,6],
        [1,2,3,4,5,6],
        [1,2,3,4,5,6],
        [1,2,3,4,5,6],
        [1,2,3,4,5,6],
        [1,2,3,4,5,6],
        [1,2,3,4,5,6],
        [1,2,3,4,5,6],
        [1,2,3,4,5,6]
    ]



def emptyCarPark(park):#option 1
    for i in range (len(park)):
        for z in range(len(park[i])):
            park[i,z]=""

def emptyCarPark(carPark):#option 2
    while space!= True:
        x=int(input("Enter the row number."))
        y=int(input("Enter column number."))
        reg=input("Enter the registration of the car please.")
        if park[x,y]!="":
            space=True
            park[x,y]=reg
        else:
            space=False

def removeACar(carPark):#option 3
    