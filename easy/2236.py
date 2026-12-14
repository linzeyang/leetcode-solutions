"""2236. Root Equals Sum of Children"""


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def checkTree(self, root: TreeNode | None) -> bool:
        assert root is not None
        assert root.left is not None
        assert root.right is not None
        return root.val == root.left.val + root.right.val
