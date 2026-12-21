"""Merge Sort üçün unit testlər."""
import unittest

from src.part1.merge_sort.merge_sort import merge_sort


class TestMergeSort(unittest.TestCase):

    def test_empty(self):
        """Boş massiv."""
        self.assertEqual(merge_sort([]), [])

    def test_single_element(self):
        """Tək element."""
        self.assertEqual(merge_sort([5]), [5])

    def test_duplicates(self):
        """Təkrarlanan açarlar."""
        self.assertEqual(merge_sort([3, 1, 3, 2, 1]), [1, 1, 2, 3, 3])

    def test_negative_and_zero(self):
        """Mənfi və sıfır dəyərlər."""
        self.assertEqual(merge_sort([0, -3, 5, -1, 0]), [-3, -1, 0, 0, 5])

    def test_already_sorted(self):
        """Artıq sıralanmış massiv."""
        self.assertEqual(merge_sort([1, 2, 3, 4]), [1, 2, 3, 4])

    def test_reverse_sorted(self):
        """Tərs sıralanmış massiv."""
        self.assertEqual(merge_sort([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5])

    def test_original_not_modified(self):
        """Orijinal siyahı dəyişməməlidir."""
        data = [3, 1, 2]
        merge_sort(data)
        self.assertEqual(data, [3, 1, 2])


if __name__ == "__main__":
    unittest.main()
