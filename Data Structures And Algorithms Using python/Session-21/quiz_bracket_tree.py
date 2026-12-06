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
    
    def count_leaves(self,node):
        if node is None:
            return 0
        if node.left is None and node.right is None:
            return 1
        return self.count_leaves(node.left) + self.count_leaves(node.right)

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
print("Total node: ",value.count_nodes(value))
print("Total Leaves: ",value.count_leaves(value))'''

# 3.Add a recursive `height(node)` (a single leaf has height 0) and `depth_of(node, target)` that returns
#  how many steps below the root the node with the target value is, or -1 if absent.
#  Test 'Final' (0), 'Semi 2' (1), a team name (2) and a name not in the bracket (-1), 
# and print the tree height (2).

'''class TreeNode:
    def __init__(self,value):
        self.value = value
        self.left = None
        self.right = None

    def count_nodes(self,node):
        if node is None:
            return 0
        
        return 1 + self.count_nodes(node.left) + self.count_nodes(node.right)
    
    def count_leaves(self,node):
        if node is None:
            return 0
        if node.left is None and node.right is None:
            return 1
        return self.count_leaves(node.left) + self.count_leaves(node.right)
        
    
    def height(self,node):
        if node is None:
            return -1
        return 1 + max(self.height(node.left),self.height(node.right))
    
    def depth_of(self,node, target):
        if node is None:
            return -1
        if node.value == target:
            return 0
        
        left_depth = self.depth_of(node.left, target)

        if left_depth != -1:
            return 1 + self.depth_of(node.left,target)
        
        right_depth = self.depth_of(node.right,target)

        if right_depth != -1:
            return 1 + self.depth_of(node.right,target)
        else:
            return -1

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
print("Total node: ",value.count_nodes(value))
print("Total Leaves: ",value.count_leaves(value))
print("Tree Height: ",value.height(value))
print("Tree depth: ",value.depth_of(value,"Team A"))
print("Tree depth: ",value.depth_of(value,"Team x"))
print("Tree depth: ",value.depth_of(value,"Final"))
'''


# Task 4.Finish 'quiz_bracket_tree.py' with `build_bracket(teams)` that recursively builds a bracket
#  from a list of 8 team names by splitting the list in half: one team becomes a leaf, 
# otherwise create a 'Match' node whose children are the two halves.
#  Test with 8 teams: 15 nodes, 8 leaves, height 3. Paste the outputs as a comment at the end
#  and push the folder to 'dsa_python_portfolio'.

teams = [
    "India",
    "Australia",
    "England",
    "Pakistan",
    "New Zealand",
    "South Africa",
    "Sri Lanka",
    "West Indies"
]

class TreeNode:
    def __init__(self,root):
        self.root = root
        self.left = None
        self.right = None



def built_brackets(team):
        if len(team) == 1:
            return TreeNode(team[0])

        mid_num = len(team)//2

        left_half = team[:mid_num]
        right_half = team[mid_num:]

        root = TreeNode("Match")
        

        root.left = built_brackets(left_half)
        root.right = built_brackets(right_half)

        return root

def Total_Leaves(root):
         if root is None:
              return 0
         if root.left is None and root.right is None:
              return 1
         return Total_Leaves(root.left) + Total_Leaves(root.right)

def Total_Nodes(root):
      if root is None:
            return 0
      return 1 + Total_Nodes(root.left) + Total_Nodes(root.right)

def Height(root):
      if root is None:
            return -1
      return 1 + max(Height(root.left),Height(root.right))


built_brackets(teams)
print("Total Leaves:",Total_Leaves(built_brackets(teams)))
print("Total Node:",Total_Nodes(built_brackets(teams)))
print("Height: ",Height(built_brackets(teams)))