class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def preorder(node):
    if node is None:
        return []
    return [node.value] + preorder(node.left) + preorder(node.right)


def inorder(node):
    if node is None:
        return []
    return inorder(node.left) + [node.value] + inorder(node.right)

def postorder(node):
    if node is None:
        return []
    return postorder(node.left) + postorder(node.right) + [node.value]

def count(node):
    if node is None:
        return 0
    return 1 + count(node.left) + count(node.right)

def invert(node):
    if node is None:
        return 
    node.left, node.right = node.right, node.left
    invert(node.left)
    invert(node.right)
    return node

root = Node(4)
root.left = Node(2)
root.right = Node(6)
root.left.left = Node(1)
root.left.right = Node(3)

print("preorder :", preorder(root))
print("inorder  :", inorder(root))
print("postorder:", postorder(root))
print("count:", count(root))
invert(root)
print("inverted preorder :", preorder(root))
print("inverted inorder  :", inorder(root))
print("inverted postorder:", postorder(root))
print("count:", count(root))