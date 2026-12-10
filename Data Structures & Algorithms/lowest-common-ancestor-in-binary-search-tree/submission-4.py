# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        parents = collections.defaultdict(list)
        d = collections.deque([([],root)])

        while d:
            ans, node = d.popleft()
            
            if node:                
                par = ans.copy()
                par.append(node)
                if node in (p,q):
                    parents[node]=par
                if len(parents)==2:
                    break
                d.append((par,node.left))
                d.append((par,node.right))
        
        for i,n in enumerate(list(zip(parents[p], parents[q]))):
            if n[0] != n[1] and i > 0:
                return parents[p][i-1]
        
        return parents[p][i]

        