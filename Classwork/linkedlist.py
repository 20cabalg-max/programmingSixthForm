class Node():

    def __init__(self, theValue):
        self.value = theValue
        self.nextNode = None

    def getValue(self):
        return self.value

    def getNextNode(self):
        return self.nextNode

    def setValue(self, newValue):
        self.value = newValue

    def setNextNode(self, newNode):
        self.nextNode = newNode


node1 = Node("Bob")
headPointer = node1
node2 = Node("Tony")
headPointer.setNextNode(node2)
node3 = Node("Ivan")
headPointer.getNextNode().setNextNode(node3)
node4 = Node("Matt")
headPointer.getNextNode().getNextNode().setNextNode(node4)
node5 = Node("George")
headPointer.getNextNode().getNextNode().getNextNode().setNextNode(node5)


current = headPointer

while current != None:
    print(current.getValue())
    current = current.getNextNode()
