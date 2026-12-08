# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Codec:

    def serialize(self, root):
        """Encodes a tree to a single string.
        
        :type root: TreeNode
        :rtype: str
        """
        encoded = []
        def dfs(node):
            if not node:
                encoded.append('#')
                return

            encoded.append(str(node.val))
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return ','.join(encoded)
        # Time: O(n), Space: O(n)
        

    def deserialize(self, data):
        """Decodes your encoded data to tree.
        
        :type data: str
        :rtype: TreeNode
        """
        vals = data.split(',') # [1,2,#,#,3,4,#,#,5,#,#]
        i = 0

        def build():
            nonlocal i
            val = vals[i]
            i += 1

            if val == '#':
                return None
            else:
                node = TreeNode(int(val))
                node.left = build()
                node.right = build()
                return node
    
        return build()
        # Time: O(n), Space: O(n)

# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# ans = deser.deserialize(ser.serialize(root))

"""
root = [1,2,3,null,null,4,5]

'1,2,#,#,3,4,#,#,5,#,#'

                1
              2.  3
             # # 4. 5

    1
none none
"""