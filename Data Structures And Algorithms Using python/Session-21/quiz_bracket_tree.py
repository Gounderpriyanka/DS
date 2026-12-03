# Task 1.Write 'quiz_bracket_tree.py' in a folder named 'quiz_bracket_tree' with a class `TreeNode` holding `value`,
# `left` and `right`. Build by hand the 7-node knockout bracket of a fictional inter-college
#  quiz: the 4 leaves are team names, and 'Semi 1', 'Semi 2' and 'Final' are their parents. 
# Print the root's value, its left child's value and the name of the left-most team.


'''class TreeNode:
    def __init__(self,value):
        self.value = value
        self.left = None
        self.right = None

value = TreeNode("Final")
value.left = TreeNode("Semi 1")
value.right = TreeNode("Semi 2")
value.left.left = TreeNode("Team A")
value.left.right = TreeNode("Team B")

value.right.left = TreeNode("Team C")
value.right.right = TreeNode("Team D")

print("Root Value:",value.value)
print("Left child value:",value.left.value)
print("Left most Team:",value.left.left.value)'''

# 2.Add recursive functions `count_nodes(node)` and `count_leaves(node)` to 'quiz_bracket_tree.py'.
# Test on your 7-node bracket (7 nodes and 4 leaves) and on `None` (0 and 0).
# Constraint: Do not use loops; use recursion with the base case `node is None`.

'''class TreeNode:
    def __init__(self,value):
        self.value = value
        self.left = None
        self.right = None

    def count_nodes(self,node):
        if node is None:
            return 0
        
        return 1 + self.count_nodes(node.left) + self.count_nodes(node.right)

            



value = TreeNode("Final")
value.left = TreeNode("Semi 1")
value.right = TreeNode("Semi 2")
value.left.left = TreeNode("Team A")
value.left.right = TreeNode("Team B")

value.right.left = TreeNode("Team C")
value.right.right = TreeNode("Team D")

print("Root Value:",value.value)
print("Left child value:",value.left.value)
print("Left most Team:",value.left.left.value)
print("Total node: ",value.count_nodes(value))'''

# 3.Add a recursive `height(node)` (a single leaf has height 0) and `depth_of(node, target)` that returns
#  how many steps below the root the node with the target value is, or -1 if absent.
#  Test 'Final' (0), 'Semi 2' (1), a team name (2) and a name not in the bracket (-1), 
# and print the tree height (2).

