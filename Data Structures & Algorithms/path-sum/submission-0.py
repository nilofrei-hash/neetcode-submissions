# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        self.targetSum = targetSum
        def dfs(root, Summe):
            if root is None:
                return False
            Summe += root.val  
            if root.left is None and root.right is None:
                return Summe == self.targetSum 
            return (dfs(root.right, Summe) or dfs(root.left, Summe))
        return dfs(root, 0)
                
        