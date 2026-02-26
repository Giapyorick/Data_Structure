class AVLNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:

    def get_height(self, node):
        if not node:
            return 0
        return node.height

    def get_balance(self, node):
        if not node:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)

    def right_rotate(self, y):
        x = y.left
        T2 = x.right

        x.right = y
        y.left = T2

        y.height = 1 + max(self.get_height(y.left),
                           self.get_height(y.right))
        x.height = 1 + max(self.get_height(x.left),
                           self.get_height(x.right))

        return x

    def left_rotate(self, x):
        y = x.right
        T2 = y.left

        y.left = x
        x.right = T2

        x.height = 1 + max(self.get_height(x.left),
                           self.get_height(x.right))
        y.height = 1 + max(self.get_height(y.left),
                           self.get_height(y.right))

        return y

    def insert(self, root, key):

        if not root:
            return AVLNode(key)

        if key < root.key:
            root.left = self.insert(root.left, key)
        else:
            root.right = self.insert(root.right, key)

        root.height = 1 + max(self.get_height(root.left),
                              self.get_height(root.right))

        balance = self.get_balance(root)

        # LL
        if balance > 1 and key < root.left.key:
            return self.right_rotate(root)

        # RR
        if balance < -1 and key > root.right.key:
            return self.left_rotate(root)

        # LR
        if balance > 1 and key > root.left.key:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)

        # RL
        if balance < -1 and key < root.right.key:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

        return root

    def inorder(self, root):
        if not root:
            return
        self.inorder(root.left)
        print(root.key, end=" ")
        self.inorder(root.right)

    # 🔥 Hàm vẽ cây đẹp
    def print_tree(self, node, indent="", last=True):
        if node is not None:
            print(indent, end="")

            if last:
                print("└── ", end="")
                indent += "    "
            else:
                print("├── ", end="")
                indent += "│   "

            print(f"{node.key} (h={node.height})")

            self.print_tree(node.left, indent, False)
            self.print_tree(node.right, indent, True)


def main():
    avl = AVLTree()
    root = None

    numbers = [10, 33, 20, 14, 30, 25]

    for num in numbers:
        root = avl.insert(root, num)

    print("Inorder:")
    avl.inorder(root)

    print("\n\nCấu trúc cây AVL:")
    avl.print_tree(root)


if __name__ == "__main__":
    main()
