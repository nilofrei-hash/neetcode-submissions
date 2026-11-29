# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        self.Liste = []
        def ifs(root):
            if root is None:
                return 
            ifs(root.left)
            self.Liste.append(root.val)
            ifs(root.right)
        ifs(root)
        return self.Liste 