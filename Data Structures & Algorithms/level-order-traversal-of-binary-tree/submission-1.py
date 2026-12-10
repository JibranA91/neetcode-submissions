# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
            
        q = collections.deque([(0,root)])
        depth = collections.defaultdict(list)

        while q:
            d, node = q.popleft()
            depth[d].append(node.val)

            if node.left:
                q.append((d+1, node.left))
            if node.right:
                q.append((d+1, node.right))
        
        return [depth[i] for i in range(len(depth))]
