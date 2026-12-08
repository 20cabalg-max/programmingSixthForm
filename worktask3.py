def getPword(attempt):
    if attempt==1:
        password=input("Enter password.")
        while len(password)>8 or len(password)<6:
            print("Error. Password must be 6 to 8 characters long.")
            password=input("Enter your password.")
        password2=input("Enter password again.")
        if password2!=password:
            print("Error - passwords do not match")
        else:
            print("Password change successful.")
    else:
        password=input("Re-enter your password.")
        while len(password)>8 or len(password)<6:
            print("Error. Password must be 6 to 8 characters long.")
            password=input("Enter your password.")
        password2=input("Enter password again.")
        if password2!=password:
            print("Error - passwords do not match")
        else:
            print("Password change successful.")

attempts=int(input("Enter the number of times you have tried to log in."))
getPword(attempts)


#def lengthcheck(password):
    #while len(password)>8 or len(password)<6:
       #print("Error. Password must be 6 to 8 characters long.")
        #password=input("Enter your password.")