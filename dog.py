#class definition
class Dog():  # its the blueprint for the object

    #constructor
    def __init__(self, theName, theColour):#holds the attributes of the object
        self._name = theName
        self._colour = theColour
        self._age = 0
    
    #getters methods
    def getName(self):
        return self._name
    
    def getColour(self):
        return self._colour
    
    def getName(self, newName):
        self._name = newName
    
    def birthday(self):
        self.age=self._age+1
        print("Happy birthday")
        print("You have reached "+str(myDog3.getAge())+" years old")

    def setColour(self, newColour):
        self._colour = newColour

#    main program



myDog1 = Dog("Richard","golden")#this information for the identifier is saved in a location in memory#
myDog2 = Dog("Bob","grey")
myDog3 = Dog("Pablo","Unknown")

def checkColour(dogObject):
    dogColour= dogObject.getColour()
    if dogColour=="Unknown":
        newColour=input("Enter new colour")
        myDog3.setColour(newColour)

    print("Name: "+myDog3.getName()+", "+myDog3.getColour())



print(myDog1.getName())#so when you print it out then it shows the location in memory
print(myDog2.getName())


print(myDog3.getColour())
print(myDog3.getAge())
