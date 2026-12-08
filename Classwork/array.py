listName=["Bob","Jake","Nathen","Chris","Baker","Harrison","Doaks","Alexander","Rick","Hershall"]
name=input("Enter the name that you want.")
for i in range(0,10):
    if listName[i]==name:
        print("The name "+name+" has been found.")
    else:
        print("The name is not in space "+str(i))