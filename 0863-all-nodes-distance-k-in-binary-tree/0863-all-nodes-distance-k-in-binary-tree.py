# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
                # handle empty tree
        if root is None:
            return []  # no nodes to return

        path = []  # will store nodes from root -> target

        def find_path(node):
            # if we fell off the tree, target isn't here
            if node is None:
                return False  # not found

            path.append(node)  # choose: put this node on the current path

            # if this is the target, we're done
            if node == target:
                return True  # found target

            # search left subtree
            if find_path(node.left):
                return True  # found in left

            # search right subtree
            if find_path(node.right):
                return True  # found in right

            path.pop()  # undo choice: target not in this branch
            return False  # not found here

        find_path(root)  # populate path

        result = []  # store answer values

        def collect_k_down(node, dist, blocker):
            # stop if out of bounds
            if node is None:
                return  # nothing to do

            # stop if this is the blocked subtree
            if node == blocker:
                return  # do not traverse into blocked node

            # if we've reached required distance, collect value
            if dist == 0:
                result.append(node.val)  # this node is exactly dist away
                return  # no need to go deeper

            # otherwise, keep going down
            collect_k_down(node.left, dist - 1, blocker)  # go left
            collect_k_down(node.right, dist - 1, blocker)  # go right

        # walk from target back up toward root using the path list
        # j = 0 means path[-1] (target), j = 1 means parent(target), etc.
        j = 0  # distance from target going upward
        while j < len(path):
            node = path[len(path) - 1 - j]  # current ancestor node
            remaining = k - j  # how far down we still need to go from this ancestor

            # if remaining distance is negative, ancestors above are too far
            if remaining < 0:
                break  # no more possible contributions

            # blocker is the node we came from (toward target), so we don't go back into it
            blocker = None  # default: no blocker
            if j > 0:
                blocker = path[len(path) - j]  # the child on the path toward target

            collect_k_down(node, remaining, blocker)  # collect nodes in allowed subtree

            j += 1  # move one ancestor up

        return result  # return collected values