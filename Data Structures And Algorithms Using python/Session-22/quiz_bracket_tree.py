#1.Add a recursive `preorder(node, depth=0)` to 'quiz_bracket_tree.py' that prints each node's value
# indented by two spaces per depth, so the printout looks like a bracket outline.
#  Run it on the 8-team bracket from `build_bracket`.
#  Hint: print the current node first, then call the function for `node.left` and `node.right` with
#  `depth + 1`.

class node:
    def __init__(self,node):
        self.node = node
        self.left = None
        self.right = None


n1 = node("Match")
n1.left = node("Match")
n1.left.left = node("A")
n1.left.right = node("B")

n1.right = node("Match")
n1.right.left = node("C")
n1.right.right = node("D")

def preOrder(node,depth = 0):
    if node == None:
        return
    print("  " * depth + node.node)
    preOrder(node.left,depth + 1)
    preOrder(node.right,depth + 1)

preOrder(n1)

#2.Add `inorder(node)` that returns a list of all values in left, node, right order, 
# and `seeding_order(root)` that uses it to return only the team names (the leaves) from left to right.
#  Test on the 8-team bracket: the inorder list has 15 values and the seeding order has 8 names.

