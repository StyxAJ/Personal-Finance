class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def same(a, b):
    if a is None and b is None:
        return True
    if a is None or b is None:
        return False
    return a.value == b.value and same(a.left, b.left) and same(a.right, b.right)

p = Node(1)
p.left = Node(2)
p.right = Node(3)

q = Node(1)
q.left = Node(2)
q.right = Node(3)

r = Node(1)
r.left = Node(2)
r.right = Node(9)

print("p vs q:", same(p, q))
print("p vs r:", same(p, r))
print("p vs None:", same(p, None))
print("None vs None:", same(None, None))