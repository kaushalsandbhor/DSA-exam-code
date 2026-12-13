# Hash table using chaining (each index holds a list of [key, value] pairs)
tablesize = 10
hashtable = [[] for i in range(tablesize)]

def hashing(key):
    return hash(key) % tablesize

def insert(key, value):
    index = hashing(key)
    for pair in hashtable[index]:
        if pair[0] == key:          # key already present: update its value
            pair[1] = value
            return
    hashtable[index].append([key, value])

def search(key):
    index = hashing(key)
    for i in hashtable[index]:
        if i[0] == key:
            return i[1]
    return None

def delete(key):
    index = hashing(key)
    for i in hashtable[index]:
        if i[0] == key:
            hashtable[index].remove(i)
            return True
    return False

def display():
    for i in range(tablesize):
        print(f"Index {i}: {hashtable[i]}")

# Main
while True:
    print("\nMenu:")
    print("1. Insert")
    print("2. Search")
    print("3. Delete")
    print("4. Display")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        key = int(input("Enter key: "))
        value = input("Enter value: ")
        insert(key, value)
        print("Inserted successfully.")

    elif choice == '2':
        key = int(input("Enter key to search: "))
        val = search(key)
        if val is not None:
            print(f"Value found: {val}")
        else:
            print("Key not found.")

    elif choice == '3':
        key = int(input("Enter key to delete: "))
        if delete(key):
            print("Key deleted successfully.")
        else:
            print("Key not found.")

    elif choice == '4':
        print("Current Hashtable:")
        display()

    elif choice == '5':
        print("Exiting...")
        break

    else:
        print("Invalid choice. Try again.")
