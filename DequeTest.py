from lectrace import text, note

# Author: Elijah Hulka #
# Date of Latest Modification: 12/31/2026 #
# Contact Info: eh3102@princeton.edu #

# Define the Deque class #
class Deque:

    # Define child class #
    class Node:

        # Child constructor #
        def __init__(self, lastNode, item, nextNode):

            self.lastNode = lastNode
            self.item = item
            self.nextNode = nextNode

    # Parent constructor #
    def __init__(self): 

        self._size = 0
        self.leftEnd = None 
        self.rightEnd = None

    # Retrieval Methods #
    def isEmpty(self):

        return (self._size == 0) # @stepover

    def size(self):

        return self._size

    # Manipulation methods #
    def pushLeft(self, item):

        newNode = self.Node(None, item, self.leftEnd)

        if (self.isEmpty()): # @stepover

            self.rightEnd = newNode 
        else:

            self.leftEnd.lastNode = newNode 

        self.leftEnd = newNode 
        self._size+= 1

    def pushRight(self, item):
    
            newNode = self.Node(self.rightEnd, item, None) # @stepover
    
            if (self.isEmpty()): # @stepover
    
                self.leftEnd = newNode
            else:
    
                self.rightEnd.nextNode = newNode
    
            self.rightEnd = newNode
            self._size+= 1

    def popLeft(self):

        if (self.isEmpty()): # @stepover

            print("Unable to popLeft - Deque is empty!")
            return None

        else:

            removedItem = self.leftEnd.item
            self.leftEnd = self.leftEnd.nextNode

            if (self.leftEnd):

                self.leftEnd.lastNode = None

            else:

                self.rightEnd = None

            self._size += -1
            return removedItem
        
    def popRight(self):
    
            if (self.isEmpty()): # @stepover
    
                print("Unable to popRight - Deque is empty!")
                return None
    
            else:
    
                removedItem = self.rightEnd.item
                self.rightEnd = self.rightEnd.lastNode
    
                if (self.rightEnd):
    
                    self.rightEnd.nextNode = None
    
                else:
    
                    self.leftEnd = None
    
                self._size += -1
                return removedItem


# Test the Deque class by creating a Deque and using all its methods #
def main():

    testDeque = Deque() # @inspect testDeque._size testDeque.leftEnd.item testDeque.leftEnd.nextNode.item testDeque.rightEnd.lastNode.item testDeque.rightEnd.item 
    emptyDeque = Deque() # @stepover

    # Confirm they are empty #
    print(f"Initial Deque size: {testDeque.size()}")
    print(f"Is empty?  {testDeque.isEmpty()}")

    # Add values to both ends # 
    testDeque.pushLeft("115") # @inspect testDeque._size testDeque.leftEnd.item testDeque.leftEnd.nextNode.item testDeque.rightEnd.lastNode.item testDeque.rightEnd.item 
    testDeque.pushRight(" hii!!") # @stepover @inspect testDeque._size testDeque.leftEnd.item testDeque.leftEnd.nextNode.item testDeque.rightEnd.lastNode.item testDeque.rightEnd.item 
    testDeque.pushRight("Hello World") # @inspect testDeque._size testDeque.leftEnd.item testDeque.leftEnd.nextNode.item testDeque.rightEnd.lastNode.item testDeque.rightEnd.item 
    testDeque.pushLeft("DequeDeque") # @stepover @inspect testDeque._size testDeque.leftEnd.item testDeque.leftEnd.nextNode.item testDeque.rightEnd.lastNode.item testDeque.rightEnd.item 
    testDeque.pushRight("testing") # @stepover @inspect testDeque._size testDeque.leftEnd.item testDeque.leftEnd.nextNode.item testDeque.rightEnd.lastNode.item testDeque.rightEnd.item 
    testDeque.pushLeft(" . ") # @stepover @inspect testDeque._size testDeque.leftEnd.item testDeque.leftEnd.nextNode.item testDeque.rightEnd.lastNode.item testDeque.rightEnd.item 
    testDeque.pushLeft("API") # @stepover @inspect testDeque._size testDeque.leftEnd.item testDeque.leftEnd.nextNode.item testDeque.rightEnd.lastNode.item testDeque.rightEnd.item 
    print(f"Middle Deque size: {testDeque.size()}") # @stepover
    print(f"Is empty? {testDeque.isEmpty()}") # @stepover

    # Pop values from both ends #
    print(f"Removed: {emptyDeque.popLeft()}") # @inspect emptyDeque._size emptyDeque.leftEnd.item emptyDeque.rightEnd.item
    print(f"Removed: {emptyDeque.popRight()}") # @inspect emptyDeque._size emptyDeque.leftEnd.item emptyDeque.rightEnd.item
    print(f"Removed: {testDeque.popLeft()}") # @clear emptyDeque._size emptyDeque.leftEnd.item emptyDeque.rightEnd.item @inspect testDeque._size testDeque.leftEnd.item testDeque.leftEnd.nextNode.item testDeque.rightEnd.lastNode.item testDeque.rightEnd.item 
    print(f"Removed: {testDeque.popLeft()}") # @stepover @inspect testDeque._size testDeque.leftEnd.item testDeque.leftEnd.nextNode.item testDeque.rightEnd.lastNode.item testDeque.rightEnd.item 
    print(f"Removed: {testDeque.popRight()}") # @inspect testDeque._size testDeque.leftEnd.item testDeque.leftEnd.nextNode.item testDeque.rightEnd.lastNode.item testDeque.rightEnd.item 
    print(f"Removed: {testDeque.popLeft()}") # @stepover @inspect testDeque._size testDeque.leftEnd.item testDeque.leftEnd.nextNode.item testDeque.rightEnd.lastNode.item testDeque.rightEnd.item 

    # Review size #
    print(f"Final Deque size: {testDeque.size()}") # @stepover
    print(f"Is empty? {testDeque.isEmpty()}") # @stepover

if __name__ == "__main__":
    main()