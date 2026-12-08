def carPark(row,column):
    park=[["empty" for i in range(6)]for j in range(10)]
    
    registration = input("Enter your registration number for your car.")
    park[row][column] = registration
    for i in range(len(park)):
        for j in range(len(park[i])):
            print(park[i][j], end = "   ")
        if j == len(park[i])-1:
            print()
    choice= input("Do you want to continue?")
    while choice == "yes":
     registration = input("Enter your registration number for your car.")
     row = int(input("Enter the row you want from 1 to 10 "))-1
     column = int(input("Enter the column you want from 1 to 6 "))-1            
     
    
    

row = int(input("Enter the row you want from 1 to 10 "))-1
column = int(input("Enter the column you want from 1 to 6 "))-1

carPark(row,column)

    