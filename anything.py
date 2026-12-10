class Node:
    def _init__(self,data):
        self.data = data
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def add(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head

            while current.next is not None:
                current = current.next

    def display(self):
        current  = self.head

        while current is not None:
            print(current.data, end = " -> ")
            current = current.next

        print("None")

    def search(self,data):
        current = self.head

        while current is not None:
            if current.data == value:
                return True



    class Node:
    def __init__(self,data):


class LinkedInList:
    def __init__(self,data):
        self.data = data
        self.next = None

    def insert_in_linkedlist(head, new_data):
        new_node = Node(new_data)
        new_node.next = head
        head = new_node
        return head

    def remove_from_linkedlist(head, del_data):
        if del_data == 0:
            return head.next
        node = head
        for d in range(del_data - 1):
            node = node.next
        node.next = node.next.next
        return head

    def find_in_linkedlist(head, find_data):
        if find_data == head:
            return head

        
        for i in range(find_data - 1):





class Node:
    def __init__(self, data):
        self.data = data#initializes data
        self.next = None#points to next node which is none


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_end(self, data):
        new_node = Node(data)

        if self.head == None:
            self.head = new_node
            return "added"

        current = self.head

        while current.next != None:
            current = current.next

        current.next = new_node

    def display(self):
        current = self.head

        while current != None:
            print(current.data)
            current = current.next
        print("Done traversing")

    def insert_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def search(self, target):
        current = self.head
        while current != None:
            if current.data == target:
                return True

            current = current.next
        return False

    def delete(self, target):
        if self.head == None:
            return "List is empty"
        
        if self.head.data == target:
            self.head = self.head.next
            return "Deleted"

        previous = self.head
        current = self.head.next

        while current != None:
            if current.data == target:
                previous.next = current.next
            return "Deleted"

        previous = current 
        current = current.next

        return "Value not found"



students = LinkedList()

students.insert_end(1001)
students.insert_end(1002)
students.insert_end(1003)
students.insert_end(1004)
students.insert_end(1005)

students.display()

def insert_beginning(self, data):
    new_node = Node(data)
    new_node.next = self.head
    self.head = new_node

def insert_end(self, data):
    new_node = Node(data)

    if self.head == None:
        self.head = new_node
        return "added"

    current = self.head
    while current.next != None:
        current = current.next
    current.next = new_node


stud = LinkedList()

stud.insert_end(10)
stud.insert_end(20)

def search(self, target):
    current = self.head

    while current != None:
        if current.data == target:
            return True

        current = current.next

    return False

def delete(self, target):
    if self.head == None:
        return "List is empty"

    if self.head.data == target:
        self.head = self.head.next
        return "Deleted"

    previous = self.head
    current = self.head.next

    while current != None:
        if current.data == target:
            previous.next = current.next
            return "Deleted"

        previous = current
        current = current.next

    return "value not found"

stud.delete(20)

stud.display()

def search(self, target):
    current = self.head

    while current != None:
        if current.data == target:
            return True
        current = current.next
    return False


            



            current = current.next

        return False
             



class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)

        if self.head == None:
            self.head = new_node
            return "added"

        current= self.head

        while current.next != None:
            current = current.next

        current.next = new_node

    def display(self):
        current = self.head

        while current != None:
            print(current.data,", ")
            current = current.next


    def search(self, target):
        if self.head.data == target:
            return True

        current = self.head

        while current != None:
            if current.data == target:
                print("Value found..")
            current = current.next
        return False

    def insert_beginning(self, data):
        new_node = Node(data)

        new_node.next = self.head
        self.head = new_node

    def insert_end(self, data):
        new_node = Node(data)
        current = self.head

        if self.head == None:
            self.head = new_node
            return "done"

        while current.next != None:
            current = current.next
        current.next = new_node

###STACKS
#push()- adds to stack
#pop()- removes from stack
#peek() - view the top element
#isEmpty() - check whether the stack is empty

stack = []

stack.append(10)
stack.append(20)
stack.append(30)

print(stack)

stack.pop()

print(stack[-1])

if len(stack) == 0:
    print("Tis wmpty")
else:
    print("Stack is not empty")


class Stack:
    def __init__(self):
        self.stack = []

    def push(self,data):
        self.stack.append(data)

    def  pop(self):
        if len(self.stack) == 0:
            return "Stack is empty"
        
        return self.stack.pop()

    def peek(self):
        if len(self.stack) == 0:
            return "Stack is empty"
        
        return self.stack[-1]





class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)

        if self.head == None:
            self.head = new_node
            return "added"

        current= self.head

        while current.next != None:
            current = current.next

        current.next = new_node

    def display(self):
        current = self.head

        while current != None:
            print(current.data,", ")
            current = current.next


    def search(self, target):
        if self.head.data == target:
            return True

        current = self.head

        while current != None:
            if current.data == target:
                print("Value found..")
            current = current.next
        return False

    def insert_beginning(self, data):
        new_node = Node(data)

        new_node.next = self.head
        self.head = new_node

    def insert_end(self, data):
        new_node = Node(data)
        current = self.head

        if self.head == None:
            self.head = new_node
            return "done"

        while current.next != None:
            current = current.next
        current.next = new_node

###STACKS
#push()- adds to stack
#pop()- removes from stack
#peek() - view the top element
#isEmpty() - check whether the stack is empty

stack = []

stack.append(10)
stack.append(20)
stack.append(30)

print(stack)

stack.pop()

print(stack[-1])

if len(stack) == 0:
    print("Tis wmpty")
else:
    print("Stack is not empty")


class Stack:
    def __init__(self):
        self.stack = []

    def push(self, data):
        self.stack.append(data)

    def pop(self):
        if len(self.stack) == 0:
            return "Stack is empty"

        return self.stack.pop()

    def peek(self):
        if len(self.stack) == 0:
            return "Stack is emptyyy."

        return self.stack[-1]

    def is_empty(self):
        if len(self.stack) == 0:
            return True 
        else:
            return False


class Stack:
    def __init__(self):
        self.stack = []

    def push(self, data):
        self.stack.append(data)

    def pop(self):
        if len(self.stack) == 0:
            return "Tis is empty"

        return self.stack.pop()

    def peek(self):
        if len(self.stack) == 0:
            return "Thy stack is empty"

        return self.stack[-1]

    def is_empty(self):
        if len(self.stack) == 0:
            return True
        else:
            return False


#with stack overflow and underflow
class Stack:
    def __init__(self, capacity):
        self.stack = []
        self.capacity = capacity

    def push(self, data):
        if len(self.stack) == self.capacity:
            return "Stack Overflow"

        self.stack.append(data)

    def pop(self):
        if len(self.stack) == 0:
            return "Stack Underflow"

        return self.stack.pop()




class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    def preOrderTraversal(node):
        if node == None:
            return 
        print(node.data, end=", ")
        preOrderTraversal(node.left)
        preOrderTraversal(node.right)

class stack:
    def __init__(self, capacity):
        self.capacity = capacity
        self.stack = [None] * capacity
        self.top = -1

    def push(self, data):
        if self.top == self.capacity - 1:
            return "Stack Overflow."

        self.top += 1

        self.stack[self.top] = data

    def pop(self):
        if self.top == - 1:
            return "Stack Underflow"

        popped = self.stack[self.top]

        self.top -= 1

        return popped

    def peek(self):
        if self.top == - 1:
            return "Stack Underflow"

        return self.stack[self.top]

    def is_empty(self):
        if self.top == -1:
            return True
        else:
            return False




class Stack:
    def __init__(self, capacity):
        self.capacity = capacity
        self.stack = [None] * capacity
        self.top = -1

    def push(self, data):
        if self.top == self.capacity - 1:
            return "Stack Overflow"

        self.top += 1

        self.stack[self.top] = data



    def pop(self):
        if self.top == - 1:
            return "Stack Underflow"

        popped = self.stack[self.top]
        self.stack[self.top] = None
        self.top -= 1
        return popped


    def peek(self):
        if self.top == - 1:
            return "Stack Underflow"

        return self.stack[self.top]

    def is_empty(self):
        if self.top == - 1:
            return True
        else:
            return False

    def display(self):
        for i in range(self.top, -1, -1):
            print(self.stack[i])        



class Stack:
    def __init__(self, capacity):
        self.capacity = capacity
        self.stack = [None] * capacity
        self.top = -1 

    def push(self, data):

        if self.top == self.capacity:
            return "Stack Overflow"

        top += 1
        self.stack[self.top ] = data

    def peek(self):
        if self.top == - 1:
            return "Stack Underflow"

        return self.stack[self.top]

    def display(self):
        for i in range(self.top ,-1, -1):
            print(self.stack[i])

    def is_empty(self):
        if self.top == - 1 : 
            return True
        else:
            return False

    def pop(self):
        if self.top == - 1:
            return "stack Underflow"

        popped = self.stack[self.top]
        top -= 1
        return popped


class Queue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front_index = 0
        self.rear = -1

    def enqueue(self, data):
        if self.rear == self.capacity - 1:
            return "Queue Overflow"

        self.rear += 1
        self.queue[self.rear] = data

    def dequeue(self):
        if self.front > self.rear:
            return "Queue Underflow"

        dequeued = self.queue[self.front]
        front += 1
        return dequeued

    def front(self):
        if self.front_index > self.rear:
            return "Queue underflow"

        return self.queue[self.front_index]

    def is_empty(self):
        if self.front_index > self.rear:
            return True
        else:
            return False


class Queue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front_index = 0
        self.rear = -1

    def enqueue(self, data):
        if self.rear == self.capacity - 1:
            return "Queue Overflow"

        self.rear += 1
        self.queue[self.rear] = data

    def dequeue(self):
        if self.front_index > self.rear:
            return "Queue underflow"

        removed = self.queue[self.front_index]
        self.front_index += 1
        return removed

    def front(self):
        if self.front_index > self.rear:
            return "Queue Underflow"

        return self.queue[self.front_index]

    def is_empty(self):
        if self.front_index > self.rear:
            return True
        else:
            return False

    def display(self):
        if self.front_index > self.rear:
            return "Queue underflow"

        for i in range(self.front_index, self.rear + 1):
            print(self.queue[i])


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


root = Node(10)

node20 = Node(20)
node30 = Node(30)
node40 = Node(40)
node50 = Node(50)


root.left = node20
root.right = node30

node20.left = node40
node20.right = node50


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

root = Node("A")
root.left = Node("B")
root.right = Node("C")
root.right.left = Node("D")


def preOrder(root):
    if root == None:
        return 

    print(root.data)
    preOrder(root.left)
    preOrder(root.right)


def inOrder(root):
    if root == None:
        return

    inOrder(root.left)
    print(root.data)
    inOrder(root.right)

def postOrder(root):
    if root == None:
        return

    postOrder(root.left)
    postOrder(root.right)
    print(root.data)



class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class BinartyTree:

    def preOrder(self, root):
        if root == None:
            return 

        print(root.data)
        self.preOrder(root.left)
        self.preOrder(root.right)

    def inOrder(self, root):
        if root == None:
            return 

        self.inOrder(root.left)
        print(root.data)
        self.inOrder(root.right)

    def postOrder(self, root):
        if root == None:
            return 

        self.postOrder(root.left)
        self.postOrder(root.right)
        print(root.data)

    def count_nodes(self, root):
        if root == None:
            return 0

        return(1 + self.count_nodes(root.left) + self.count_nodes(root.right))

    def height(self, root):
        if root == None:
            return -1
        
        return 1 + max(self.height(root.left),self.height(root.right))

    def depth(self, root, target, level = 0):
        if root == None:
            return -1

        if root.data == target:
            return level

        left = self.depth(root.left, target, level + 1)

        if left != -1:
            return left

        return self.depth(root.right, target, level + 1)


root = Node(10)
root.left = Node(5)
root.right = Node(20)

root.left.left = Node(3)
root.left.right = Node(7)

root.right.left = Node(15)
root.right.right = Node(25)


tree = BinartyTree()

tree.postOrder(root)
tree.inOrder(root)
tree.preOrder(root)

print(tree.count_nodes(root))
print(tree.height(root))
print(tree.depth(root, 25))


BEGIN 
    INPUT number1
    INPUT number2
    SET add = number2 + number1
    OUTPUT add 
END 


BEGIN 
    SET Length = INPUT length
    SET Width = INPUT Width
    SET area = length * Width
    OUTPUT area
END 


BEGIN 
    INPUT Number1
    INPUT Number2
    INPUT Number3

   SET Average = (number1 + number2 + number3) / 3

END 

BEGIN 
    INPUT studentmark
    IF  studentmark > 50:
        OUTPUT "Pass"
    ELSE 
        OUTPUT "Fail"
    END IF 
END 


BEGIN 
    INPUT mark 



    IF mark >= 50  THEN 
        IF  mark >= 80 THEN
            OUTPUT "PASS"
        ELSE 
            OUTPUT "PASS"
        END IF 

   ELSE 
       OUTPUT "FAIL"
    ENDIF

END 


BEGIN 
    SET Discount = 0
    INPUT price

    IF price >= 200 THEN 
        IF price < 500 THEN
             SET Discount = 10%
        ELSE 
            SET Discount = 20%
        END IF
    ELSE  
        SET Discount = 0
    END IF 

    OUTPUT Discount
END

BEGIN 
    INPUT grade < 0 or  grade > 100 THEN 
         OUTPUT "INVALID MARK"


    ELSE IF grade >= 80 THEN 
       OUTPUT "A"



    ELSE IF grade >= 70 THEN 
        OUTPUT "B"



    ELSE IF grade >= 60 THEN 
        OUTPUT "C"


   ELSE IF grade >= 50 THEN 
        OUTPUT "D"

   ENDIF

END 


IF age >= 18  AND  age <= 30 THEN 
    OUTPUT "Eligible"
ELSE 
    OUTPUT "Not eligible"
ENDIF

IF day = "Saturday" OR day = "Sunday" THEN 
     OUTPUT "Weekend"
ELSE 
    OUTPUT "Weekday"
ENDIF 



class Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None    

    def insert(self, data):
        new_node = Node(data)

        if self.root == None:
            self.root = new_node
            return "inserted"

        current = self.root

        while True:
            if data < current.data:
                if current.left == None:
                    current.left = new_node
                    break
                else:
                    current = current.left

            elif data > current.data:
                if current.right == None:
                    current.right = new_node
                    break 
                else:
                    current = current.right

    def insert(self, data):
        new_node = Node(data)

        if self.root == None:
            self.root = new_node
            return "inserted" 

        current = self.root

        while True:
            if data < current.data:
                if current.left == None:
                    current.left = self.root
                    break
                else:
                    current = current.left

            elif data > current.data:
                if current.right == None:
                    current.right = new_node
                    break
                else:
                    current = current.right

            else:
                return "Duplicate value"

        return "inserted"



    def search(self, data):

        current = self.root

        while current != None:

            if data == current.data:
                return True

            elif data < current.left:
                current = current.left 

            else:
                current = current.right 

        return False 

    def find_min(self):

        if self.root == None:
            return None 

        current = self.root 

        while current.left != None:
            current = current.left

        return current.data
    
    def find_max(self):

        if self.root == None:
            return None

        current = self.root

        while current.right != None:
            current = current.right

        return current.data

    def delete(self, data):
        current = self.root
        parent = None

        while current != None and current.data != data:

            parent = current 

            if data < current.data:
                current = current.left
            else: 
                current = current.right

        if current.left == None and current.right == None:

            if parent.left == current:
                parent.left = None
            else:
                parent.right = None

    def delete(self, data):
        current = self.root
        parent = None

        if current == None:
            return "Value not found"

        if current.left == None and current.right == None:

            if parent == None:
                self.root = None

            elif parent.left == current:
                parent.left = None

            else:
                parent.right = None
        return "Deleted"
                

