# Part 1: Creating Class and Node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Test node
node1 = Node('Buksan mo by Willie Revillame')
print(node1.data)


# Part 2: Create Linked List
head = node1


# Part 3: Insert Operation

# Insert at Beginning
def insertNodeAtTheBeginning(data):
    global head
    newNode = Node(data)

    if head is None:
        head = newNode
    else:
        newNode.next = head
        head = newNode


# Traverse Linked List
def traverseLinkedList():
    current = head
    while current:
        print(current.data, end=" -> ")
        current = current.next
    print("None")


# Insert at End
def insertNodeAtTheEnd(data):
    global head
    newNode = Node(data)

    if head is None:
        head = newNode
    else:
        currentNode = head
        while currentNode.next is not None:
            currentNode = currentNode.next
        currentNode.next = newNode


# Insert After Given Node
def insertNodeAfterGivenNode(data, node):
    global head
    newNode = Node(data)

    current = head

    while current is not None:
        if current.data == node:
            newNode.next = current.next
            current.next = newNode
            return
        current = current.next

    print("The node does not exist")


# Insert songs at beginning
insertNodeAtTheBeginning('Who Knows')
insertNodeAtTheBeginning('Multo')
insertNodeAtTheBeginning('Ano na')

# Insert songs at end
insertNodeAtTheEnd('Wala')
insertNodeAtTheEnd('Ewan')

# Insert songs in the middle
insertNodeAfterGivenNode('Who Knows', 'Ano na')
insertNodeAfterGivenNode('Wala', 'Ewan')

# Display linked list
traverseLinkedList()