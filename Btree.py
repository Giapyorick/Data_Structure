class BTreeNode:
    def __init__(self, t, leaf=False):
        self.t = t
        self.leaf = leaf
        self.keys = []
        self.children = []


class BTree:
    def __init__(self, t):
        self.root = BTreeNode(t, True)
        self.t = t

    def split_child(self, parent, i):
        t = self.t
        node = parent.children[i]
        new_node = BTreeNode(t, node.leaf)

        parent.keys.insert(i, node.keys[t - 1])
        parent.children.insert(i + 1, new_node)

        new_node.keys = node.keys[t:(2*t - 1)]
        node.keys = node.keys[0:t - 1]

        if not node.leaf:
            new_node.children = node.children[t:(2*t)]
            node.children = node.children[0:t]

    def insert(self, key):
        root = self.root

        if len(root.keys) == (2*self.t - 1):
            new_root = BTreeNode(self.t)
            new_root.children.append(root)
            self.split_child(new_root, 0)
            self.root = new_root

        self._insert_non_full(self.root, key)

    def _insert_non_full(self, node, key):
        i = len(node.keys) - 1

        if node.leaf:
            node.keys.append(key)
            node.keys.sort()
        else:
            while i >= 0 and key < node.keys[i]:
                i -= 1
            i += 1

            if len(node.children[i].keys) == (2*self.t - 1):
                self.split_child(node, i)
                if key > node.keys[i]:
                    i += 1

            self._insert_non_full(node.children[i], key)

    def print_tree(self, node, indent="", last=True):
        print(indent, end="")
        if last:
            print("└── ", end="")
            indent += "    "
        else:
            print("├── ", end="")
            indent += "│   "

        print(node.keys)

        for i, child in enumerate(node.children):
            self.print_tree(child, indent, i == len(node.children) - 1)

if __name__ == "__main__":
    btree = BTree(t=2)

    numbers = [10, 20, 5, 6, 12, 30, 7, 17]

    for num in numbers:
        btree.insert(num)

    print("Cấu trúc B-Tree:")
    btree.print_tree(btree.root)

