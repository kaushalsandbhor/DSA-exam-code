# Simple Hash Table using Division Method and Linear Probing

size = 10
table = [None] * size
DELETED = "DEL"       # marker for a deleted slot, so searching keeps probing past it

def hash_func(key):
    return key % size  # division method

def insert(key):
    i = hash_func(key)
    start = i
    free = -1                          # first DELETED slot we can reuse
    while table[i] is not None:
        if table[i] == key:
            print("Key already present.")
            return
        if table[i] == DELETED and free == -1:
            free = i
        i = (i + 1) % size             # linear probing: try the next slot
        if i == start:
            break
    if free == -1 and table[i] is None:
        free = i
    if free == -1:
        print("Table full!")
        return
    table[free] = key
    print("Inserted at index", free)

def search(key):
    i = hash_func(key)
    start = i
    while table[i] is not None:
        if table[i] == key:
            print("Found at index", i)
            return
        i = (i + 1) % size
        if i == start:
            break
    print("Not found.")

def delete(key):
    i = hash_func(key)
    start = i
    while table[i] is not None:
        if table[i] == key:
            table[i] = DELETED
            print("Deleted.")
            return
        i = (i + 1) % size
        if i == start:
            break
    print("Not found.")

def display():
    print("\nHash Table:")
    for i in range(size):
        print(i, ":", table[i])

# -------- Main Program --------
while True:
    print("\n1.Insert  2.Search  3.Delete  4.Display  5.Exit")
    ch = input("Enter choice: ")

    if ch == '1':
        k = int(input("Enter key: "))
        insert(k)
    elif ch == '2':
        k = int(input("Enter key to search: "))
        search(k)
    elif ch == '3':
        k = int(input("Enter key to delete: "))
        delete(k)
    elif ch == '4':
        display()
    elif ch == '5':
        print("Exiting...")
        break
    else:
        print("Invalid choice.")
