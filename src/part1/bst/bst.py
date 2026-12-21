"""
Mövzu 4 (qeyri-xətti struktur): İkili Axtarış Ağacı (Binary Search Tree, BST).

Qayda: hər düyün üçün sol alt ağacdakı bütün açarlar ondan KİÇİK,
sağ alt ağacdakı bütün açarlar ondan BÖYÜKDÜR.
Təkrarlanan açarlar ağaca əlavə edilmir.
"""


class BSTNode:
    """Ağacın bir düyünü."""

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:

    def __init__(self):
        self.root = None
        self.size = 0

    def __len__(self):
        return self.size

    def insert(self, key):
        """
        Açar əlavə edir. Əlavə olunubsa True, açar artıq varsa False.
        Orta O(log n), ən pis hal O(n) (ağac "zəncirə" çevrilərsə).
        """
        new_node = BSTNode(key)
        if self.root is None:
            self.root = new_node
            self.size += 1
            return True

        current = self.root
        while True:
            if key == current.key:
                return False                      # Təkrarlanan açar
            if key < current.key:
                if current.left is None:
                    current.left = new_node
                    break
                current = current.left
            else:
                if current.right is None:
                    current.right = new_node
                    break
                current = current.right
        self.size += 1
        return True

    def search(self, key):
        """Açar ağacda varsa True. Orta O(log n), ən pis O(n)."""
        current = self.root
        while current is not None:
            if key == current.key:
                return True
            current = current.left if key < current.key else current.right
        return False

    def minimum(self):
        """Ən kiçik açarı qaytarır (boşdursa None). O(h)"""
        if self.root is None:
            return None
        current = self.root
        while current.left is not None:
            current = current.left
        return current.key

    def maximum(self):
        """Ən böyük açarı qaytarır (boşdursa None). O(h)"""
        if self.root is None:
            return None
        current = self.root
        while current.right is not None:
            current = current.right
        return current.key

    def inorder(self):
        """Açarları artan sırada qaytarır (sol -> kök -> sağ). O(n)"""
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node is None:
            return
        self._inorder(node.left, result)
        result.append(node.key)
        self._inorder(node.right, result)

    def height(self):
        """Ağacın hündürlüyü (boş ağac = 0, tək düyün = 1). O(n)"""
        return self._height(self.root)

    def _height(self, node):
        if node is None:
            return 0
        return 1 + max(self._height(node.left), self._height(node.right))
