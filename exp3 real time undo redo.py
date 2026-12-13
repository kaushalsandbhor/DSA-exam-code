class Stack:
    def __init__(self):
        self._items = []

    def push(self, x):
        self._items.append(x)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)

    def clear(self):
        self._items.clear()


class TextEditor:
    def __init__(self):
        self.undo_stack = Stack()
        self.redo_stack = Stack()
        # Initial empty state at the bottom of
        # undo, so undoing everything gives "".
        self.undo_stack.push("")

    def make_change(self, new_text):
        """Step 2: push new state, clear redo history."""
        self.undo_stack.push(new_text)
        self.redo_stack.clear()
        return self.display()

    def undo(self):
        """Step 3: pop from undo, push to redo."""
        # only the initial "" state left:
        if self.undo_stack.size() <= 1:
            print(" [Nothing to undo]")
            return self.display()
        self.redo_stack.push(self.undo_stack.pop())
        return self.display()

    def redo(self):
        """Step 4: pop from redo, push to undo."""
        if self.redo_stack.is_empty():
            print(" [Nothing to redo]")
            return self.display()
        self.undo_stack.push(self.redo_stack.pop())
        return self.display()

    def display(self):
        """Step 5: current state = top of undo stack."""
        return self.undo_stack.peek()


def run_tests():
    print("=== Automated test cases ===")
    ed = TextEditor()
    r = ed.make_change("Hello")
    print('1. Make Change "Hello"       ->', repr(r))
    assert r == "Hello"
    r = ed.make_change("Hello World")
    print('2. Make Change "Hello World" ->', repr(r))
    assert r == "Hello World"
    r = ed.undo()
    print('3. Undo                      ->', repr(r))
    assert r == "Hello"
    r = ed.redo()
    print('4. Redo                      ->', repr(r))
    assert r == "Hello World"
    ed.undo()
    r = ed.undo()
    print('5. Undo twice                ->', repr(r))
    assert r == ""
    r = ed.redo()
    print('6. Redo after undo           ->', repr(r))
    assert r == "Hello"
    print("All test cases passed.\n")


def menu():
    ed = TextEditor()
    while True:
        print("\n--- Undo/Redo Text Editor ---")
        print("1. Make a change")
        print("2. Undo")
        print("3. Redo")
        print("4. Display document")
        print("5. Exit")
        choice = input("Enter choice: ").strip()
        if choice == "1":
            text = input("Enter new document text: ")
            ed.make_change(text)
            print("Document =", repr(ed.display()))
        elif choice == "2":
            print("Document =", repr(ed.undo()))
        elif choice == "3":
            print("Document =", repr(ed.redo()))
        elif choice == "4":
            print("Document =", repr(ed.display()))
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    run_tests()
    menu()
