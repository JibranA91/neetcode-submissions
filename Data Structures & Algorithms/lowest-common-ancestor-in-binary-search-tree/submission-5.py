# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        self.pq_ans = {}
        def dfs(node, parents=[]):
            if not node:
                return
            ans = parents+[node]

            if node in (p,q):
                self.pq_ans[node] = ans.copy()
            
            dfs(node.left, ans)
            dfs(node.right, ans)
        
        dfs(root)
        
        return [i for i,j in zip(self.pq_ans[p], self.pq_ans[q]) if i==j][-1]

