# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def solve(self,Node):
        if Node is None:
            return 0
        left_sum = self.solve(Node.left)
        if left_sum < 0:
            left_sum = 0
        right_sum = self.solve(Node.right)
        if right_sum < 0:
            right_sum = 0
        self.maxi = max(self.maxi,left_sum + Node.val + right_sum)
        return Node.val + max(left_sum,right_sum)

    def maxPathSum(self, root: TreeNode | None) -> int:
        self.maxi = float('-inf')
        self.solve(root)
        return self.maxi
        