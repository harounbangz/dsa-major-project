
class Stack:
    def __init__(self, capacity):
        self.capacity = capacity
        self.stack = []

    # Check whether the stack is empty
    def is_empty(self):
        return len(self.stack) == 0

    # Check whether the stack is full
    def is_full(self):
        return len(self.stack) == self.capacity

    # Add an element to the stack
    def push(self, item):
        if self.is_full():
            print("Stack Overflow! Cannot add more elements.")
        else:
            self.stack.append(item)
            print(f"{item} successfully added to the stack.")

    # Remove the top element
    def pop(self):
        if self.is_empty():
            print("Stack Underflow! The stack is empty.")
        else:
            removed_item = self.stack.pop()
            print(f"Removed element: {removed_item}")

    # View the top element without removing it
    def peek(self):
        if self.is_empty():
            print("The stack is empty. Nothing to peek.")
        else:
            print(f"Top element: {self.stack[-1]}")

    # Display all stack elements
    def display(self):
        if self.is_empty():
            print("The stack is currently empty.")
        else:
            print("\nStack elements (Top to Bottom):")
            for item in reversed(self.stack):
                print(item)

    # Return the current number of elements
    def size(self):
        return len(self.stack)

# Main program
def main():

    print("===================================")
    print("       STACK IMPLEMENTATION")
    print("===================================")

    # Get stack capacity
    while True:
        try:
            capacity = int(input("Enter maximum stack capacity: "))

            if capacity <= 0:
                print("Capacity must be greater than zero.")
                continue

            break

        except ValueError:
            print("Please enter a valid whole number.")

    # Create stack object
    my_stack = Stack(capacity)

    # Display menu repeatedly
    while True:

        print("\n========== STACK MENU ==========")
        print("1. Push (Add Element)")
        print("2. Pop (Remove Element)")
        print("3. Peek (View Top Element)")
        print("4. Display Stack")
        print("5. Check if Stack is Empty")
        print("6. Check if Stack is Full")
        print("7. Display Stack Size")
        print("8. Exit")
        print("================================")

        choice = input("Enter your choice (1-8): ")

        if choice == "1":

            try:
                item = int(input("Enter element to add: "))
                my_stack.push(item)

            except ValueError:
                print("Please enter a valid whole number.")

        elif choice == "2":
            my_stack.pop()

        elif choice == "3":
            my_stack.peek()

        elif choice == "4":
            my_stack.display()

        elif choice == "5":

            if my_stack.is_empty():
                print("The stack is empty.")
            else:
                print("The stack is not empty.")

        elif choice == "6":

            if my_stack.is_full():
                print("The stack is full.")
            else:
                print("The stack is not full.")

        elif choice == "7":
            print(f"Current stack size: {my_stack.size()}")

        elif choice == "8":
            print("Exiting Stack Implementation.")
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice. Please select between 1 and 8.")

# Run the program
if __name__ == "__main__":
    main()