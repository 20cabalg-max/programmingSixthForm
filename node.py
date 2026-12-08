class LinkedList():
    def __init__(self,headData):
        self.head= Node(headData)
    
    def getHead(self):
        return self.head
    
    def add(self, newData):
        return None
    #traversing list
    def traverseList(self):

        current=self.head

        if current == None:
            print("List is empty.")
        else:
            print(current.getNext())
            while current.getNext() != None:  # repeat until we get to the end
                current = current.getNext() # reset current to next item
                print(current.getData()) # output the data

    def insertAtFront(self,data):#adding new node
        newNode=Node(data)
        if self.head==None:#if there is nothing then just make the headpointer point to new node
            self.head=newNode
        else:
            newNode.setNext(self.head)#sets the new node as to what the headpointer will point to
            self.head=newNode
    def createOrder(self,data):
        newNode=Node(data)#new node created
        current=self.head
        if current==None:
            self.head=newNode#headpointer points to the new node since there is nothing
        else:
            if newNode.getData()<current.getData():
                newNode.setNext(self.head)
                self.head=newNode
            else:
                while current.getNext()!=None and current.getNext().getData()< newNode.getData():
                    current=current.getNext()
            
            newNode.setNext(current.getNext())
            current.setNext(newNode)

class Node():
    def __init__(self,newData):
        self.data=newData
        self.next=None

    def getData(self):
        return self.data
    
    def getNext(self):
        return self.next
    
    def setNext(self,newNext):
        self.next=newNext

#####################################################
#Main Code
#####################################################




