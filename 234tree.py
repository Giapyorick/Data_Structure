class Node234:
    def __init__(self):
        self.keys = []
        self.children = []

    def is_leaf(self):
        return len(self.children) == 0

    def is_full(self):
        return len(self.keys) == 3


class Tree234:
    def __init__(self):
        self.root = Node234()

    # Split node full (3 keys)
    def split_child(self, parent, index):
        node = parent.children[index]

        left = Node234()
        right = Node234()

        # Tách keys
        left.keys = [node.keys[0]]
        right.keys = [node.keys[2]]
        mid_key = node.keys[1]

        # Nếu có con thì chia con
        if node.children:
            left.children = node.children[:2]
            right.children = node.children[2:]

        # Chèn vào parent
        parent.keys.insert(index, mid_key)
        parent.children[index] = left
        parent.children.insert(index + 1, right)

    def insert(self, key):
        root = self.root

        # Nếu root full → tạo root mới và split
        if root.is_full():
            new_root = Node234()
            new_root.children.append(root)
            self.split_child(new_root, 0)
            self.root = new_root

        self._insert_non_full(self.root, key)

    def _insert_non_full(self, node, key):
        i = len(node.keys) - 1

        if node.is_leaf():
            node.keys.append(key)
            node.keys.sort()
        else:
            # Tìm vị trí con phù hợp
            while i >= 0 and key < node.keys[i]:
                i -= 1
            i += 1

            # Nếu con sắp đi xuống full → split trước
            if node.children[i].is_full():
                self.split_child(node, i)

                # Sau split phải chọn lại hướng đi
                if key > node.keys[i]:
                    i += 1

            self._insert_non_full(node.children[i], key)

    # Duyệt inorder
    def inorder(self, node):
        if node is None:
            return

        for i in range(len(node.keys)):
            if i < len(node.children):
                self.inorder(node.children[i])
            print(node.keys[i], end=" ")

        if len(node.children) > len(node.keys):
            self.inorder(node.children[-1])

def print_tree(node, indent="", last=True):
    if node is None:
        return

    print(indent, end="")

    if last:
        print("└── ", end="")
        indent += "    "
    else:
        print("├── ", end="")
        indent += "│   "

    print(node.keys)

    for i, child in enumerate(node.children):
        print_tree(child, indent, i == len(node.children) - 1)



if __name__ == "__main__":
    tree = Tree234()

    numbers = [37, 12, 50, 8, 25, 45, 60, 15]

    for num in numbers:
        tree.insert(num)

    print("\nCấu trúc cây:")
    print_tree(tree.root)

