from collections import deque

class BinaryTree:
    def __init__(self,value):
        self.value = value
        self.right = None
        self.left = None
    def insert(self, value):
        new_node = BinaryTree(value)
        queue = deque([self])
        while queue:
            current = queue.popleft()
            if not current.left:
                current.left = new_node
                return
            else:
                queue.append(current.left)  
            if not current.right:
                current.right = new_node
                return
            else:
                queue.append(current.right)

def preorder(root,result = None):
    if result is None:
        result = []
    if root:
        result.append(root.value)
        preorder(root.left,result)
        preorder(root.right, result)
    return result
    
def inorder(root, result=None):
    if result is None:
        result = []
    if root:
        inorder(root.left, result)          
        result.append(root.value)
        inorder(root.right, result)
    return result
    
def postorder(root, result=None):
    if result is None:
        result = []
    if root:
        postorder(root.left, result)
        postorder(root.right, result)
        result.append(root.value)
    return result

def level_order(root):
    if root is None:
        return []
    result = []
    queue = deque([root])
    while queue:
        level_size = len(queue)
        current_level = []        
        for _ in range(level_size):
            node = queue.popleft()
            current_level.append(node.value)           
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(current_level)       
    return result

def count_nodes_per_level(root):
    if not root:
        return []
    counts = []
    queue = deque([root])
    while queue:
        level_size = len(queue)
        counts.append(level_size)
        for _ in range(level_size):
            current = queue.popleft()
            if current.left:
                queue.append(current.left)
            if current.right:
                queue.append(current.right)
    return counts


