class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def add(self, root, value):
        if root is None:
            return Node(value)
        if value < root.value:
            root.left = self.add(root.left, value)
        elif value > root.value:
            root.right = self.add(root.right, value)
        return root

    def delete(self, root, value):
        if root is None:
            return root
        if value < root.value:
            root.left = self.delete(root.left, value)
        elif value > root.value:
            root.right = self.delete(root.right, value)
        else:
            # Node to delete found
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left
            # Two children: Find in-order successor
            temp = self._min_value_node(root.right)
            root.value = temp.value
            root.right = self.delete(root.right, temp.value)
        return root

    def _min_value_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    def print(self, root):
        # Inorder traversal
        if root:
            self.print(root.left)
            print(root.value, end=' ')
            self.print(root.right)

    # print like tree but
    def print_tree(self, root, level=0):
        if root is not None:
            self.print_tree(root.right, level + 1)
            print(' ' * 4 * level + '->', root.value)
            self.print_tree(root.left, level + 1)
    

# Example usage:
bst = BST()
bst.root = bst.add(bst.root, 10)
bst.root = bst.add(bst.root, 5)
bst.root = bst.add(bst.root, 15)
bst.root = bst.add(bst.root, 2)
bst.root = bst.add(bst.root, 7)
bst.print_tree(bst.root)
print()
bst.root = bst.delete(bst.root, 5)
bst.print_tree(bst.root)
print()