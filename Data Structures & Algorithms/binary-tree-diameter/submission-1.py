# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        max_diameter = 0
        
        def dfs(node):
            nonlocal max_diameter
            if not node:
                return 0
                
            # Die Höhe des linken und rechten Unterbaums berechnen
            left_height = dfs(node.left)
            right_height = dfs(node.right)
            
            # Der Durchmesser an diesem Knoten ist die Summe der beiden Höhen
            max_diameter = max(max_diameter, left_height + right_height)
            
            # Die tatsächliche Höhe des aktuellen Knotens an den Elternknoten zurückgeben
            return max(left_height, right_height) + 1
            
        dfs(root)
        return max_diameter