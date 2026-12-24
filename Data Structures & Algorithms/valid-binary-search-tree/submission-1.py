# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def valid(root, minimum, maximum):
            if not root:
                return True
            
            return minimum < root.val < maximum and valid(root.left, minimum, root.val) and valid(root.right, root.val, maximum)
        
        return valid(root, -float('inf'), float('inf'))