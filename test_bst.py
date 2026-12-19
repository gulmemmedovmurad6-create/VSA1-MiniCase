"""BST üçün unit testlər."""
import unittest

from src.part1.bst.bst import BST


class TestBST(unittest.TestCase):

    def test_empty(self):
        """Boş ağac."""
        tree = BST()
        self.assertEqual(len(tree), 0)
        self.assertFalse(tree.search(1))
        self.assertIsNone(tree.minimum())
        self.assertIsNone(tree.maximum())
        self.assertEqual(tree.inorder(), [])
        self.assertEqual(tree.height(), 0)

    def test_single_element(self):
        """Tək element."""
        tree = BST()
        self.assertTrue(tree.insert(5))
        self.assertTrue(tree.search(5))
        self.assertEqual(tree.minimum(), 5)
        self.assertEqual(tree.maximum(), 5)
        self.assertEqual(tree.height(), 1)

    def test_duplicates_ignored(self):
        """Təkrarlanan açarlar əlavə edilmir."""
        tree = BST()
        tree.insert(3)
        self.assertFalse(tree.insert(3))
        self.assertEqual(len(tree), 1)

    def test_negative_and_zero(self):
        """Mənfi və sıfır dəyərlər."""
        tree = BST()
        for key in [0, -5, 5, -1]:
            tree.insert(key)
        self.assertEqual(tree.inorder(), [-5, -1, 0, 5])
        self.assertTrue(tree.search(-1))
        self.assertFalse(tree.search(-2))

    def test_inorder_is_sorted(self):
        tree = BST()
        for key in [50, 30, 70, 20, 40, 60, 80]:
            tree.insert(key)
        self.assertEqual(tree.inorder(), [20, 30, 40, 50, 60, 70, 80])
        self.assertEqual(tree.height(), 3)

    def test_sorted_input_makes_chain(self):
        """Artan sıra ilə əlavə: ağac zəncirə çevrilir (hündürlük = n)."""
        tree = BST()
        for key in range(1, 8):
            tree.insert(key)
        self.assertEqual(tree.height(), 7)

    def test_min_max(self):
        tree = BST()
        for key in [8, 3, 10, 1, 14]:
            tree.insert(key)
        self.assertEqual(tree.minimum(), 1)
        self.assertEqual(tree.maximum(), 14)


if __name__ == "__main__":
    unittest.main()
