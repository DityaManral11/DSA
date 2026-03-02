# Linked List using Array - Insert at End

MAX = 10

data = [0] * MAX
next = [0] * MAX

head = -1
free = 0


# Initialize free list
for i in range(MAX - 1):
    next[i] = i + 1
next[MAX - 1] = -1


def insert_end(value):
    global head, free

    if free == -1:
        print("Overflow")
        return

    new_node = free
    free = next[free]

    data[new_node] = value
    next[new_node] = -1

    if head == -1:
        head = new_node
        return

    temp = head
    while next[temp] != -1:
        temp = next[temp]

    next[temp] = new_node


def display():
    temp = head
    while temp != -1:
        print(data[temp], end=" -> ")
        temp = next[temp]
    print("NULL")


# Main
insert_end(5)
insert_end(15)
insert_end(25)
insert_end(35)

display()
