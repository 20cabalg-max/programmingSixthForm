found=False
name=["Bob","Steward","Ralf","Rewan"]
findName=input("Enter a name you are looking for.")
for i in range(0,len(name)):
    if name[i]==findName:
        print(name[i])
        studentRecord=i+1
        print("Student record is",studentRecord)
        found=True
if found==False:
    print("Not found.")