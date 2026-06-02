from main import*

#       10
#     /    \
#    5      15
#   / \    /  \
#  2   7  8    3

root = BinaryTree(10)
for value in [5, 15, 2, 7, 8, 3]:
    root.insert(value)
print("\t1 дерево:")
print("Preorder обход:", preorder(root))
print("Inorder обход:", inorder(root))
print("Postorder обход:", postorder(root))
print("Level_order (обход в ширину):",level_order(root))
print("Узлы по уровням:", count_nodes_per_level(root))

#                  17
#             /          \
#          5                11
#       /     \          /      \
#     7        25      3         30
#    / \      /  \    / \       /  \
#   9  14   35   20  33  39   45   40

root1 = BinaryTree (17)
for value in [5, 11, 7, 25, 3, 30, 9, 14, 35, 20, 33, 39, 45, 40]:
    root1.insert(value)
print("\t2 дерево:")
print("Preorder обход:", preorder(root1))
print("Inorder обход:", inorder(root1))
print("Postorder обход:", postorder(root1))
print("Level_order (обход в ширину):",level_order(root1))
print("Узлы по уровням:", count_nodes_per_level(root1))

#       6
#     /    \
#    3     7

root2 = BinaryTree(6)
for value in [3, 7]:
    root2.insert(value)
print("\t3 дерево:")
print("Preorder обход:", preorder(root2))
print("Inorder обход:", inorder(root2))
print("Postorder обход:", postorder(root2))
print("Level_order (обход в ширину):",level_order(root2))
print("Узлы по уровням:", count_nodes_per_level(root2))