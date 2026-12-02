
from collections import deque

# Define the Binary Tree Node
class Node:

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

# Construct the exact 31-node tree
def build_tree(index, total_nodes=31):

    if index > total_nodes:
        return None

    root = Node(index)

    root.left = build_tree(index * 2, total_nodes)
    root.right = build_tree(index * 2 + 1, total_nodes)

    return root

# Pre-order: Root, Left, Right
def preorder(root):

    if root is None:
        return []

    return (
        [root.data]
        + preorder(root.left)
        + preorder(root.right)
    )

# In-order: Left, Root, Right
def inorder(root):

    if root is None:
        return []

    return (
        inorder(root.left)
        + [root.data]
        + inorder(root.right)
    )

# Post-order: Left, Right, Root
def postorder(root):

    if root is None:
        return []

    return (
        postorder(root.left)
        + postorder(root.right)
        + [root.data]
    )

# Level-order traversal using a queue
def levelorder(root):

    if root is None:
        return []

    result = []
    queue = deque([root])

    while queue:

        current = queue.popleft()
        result.append(current.data)

        if current.left:
            queue.append(current.left)

        if current.right:
            queue.append(current.right)

    return result

# Display the tree structure
def display_tree(root, level=0, prefix="Root: "):

    if root is not None:

        print(" " * (level * 4) + prefix + str(root.data))

        display_tree(root.left, level + 1, "L--- ")
        display_tree(root.right, level + 1, "R--- ")

# Main program
def main():

    root = build_tree(1)

    print("=" * 55)
    print("       BINARY TREE TRAVERSAL PROGRAM")
    print("=" * 55)

    print("\nBINARY TREE STRUCTURE:")
    display_tree(root)

    print("\n1. PRE-ORDER TRAVERSAL")
    print("Root -> Left -> Right")
    print(preorder(root))

    print("\n2. IN-ORDER TRAVERSAL")
    print("Left -> Root -> Right")
    print(inorder(root))

    print("\n3. POST-ORDER TRAVERSAL")
    print("Left -> Right -> Root")
    print(postorder(root))

    print("\n4. LEVEL-ORDER TRAVERSAL")
    print("Level by Level")
    print(levelorder(root))

    print("\n" + "=" * 55)
    print("BINARY TREE TRAVERSAL COMPLETED")
    print("=" * 55)

if __name__ == "__main__":
    main()