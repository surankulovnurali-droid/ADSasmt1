class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def add_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")


lst = LinkedList()

n = int(input("Сколько элементов добавить в начало? "))

for i in range(n):
    x = int(input("Введите число: "))
    lst.add_beginning(x)

print("Список:")
lst.print_list()