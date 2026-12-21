"""Əlaqəli siyahı üçün unit testlər."""
import unittest

from src.part1.linked_list.linked_list import LinkedList


class TestLinkedList(unittest.TestCase):

    def test_empty_list(self):
        """Boş struktur."""
        lst = LinkedList()
        self.assertTrue(lst.is_empty())
        self.assertEqual(len(lst), 0)
        self.assertEqual(lst.to_list(), [])
        self.assertEqual(lst.find(5), -1)
        self.assertFalse(lst.remove(5))

    def test_single_element(self):
        """Tək element: head və tail eyni düyündür."""
        lst = LinkedList()
        lst.append(7)
        self.assertEqual(lst.to_list(), [7])
        self.assertIs(lst.head, lst.tail)
        self.assertTrue(lst.remove(7))
        self.assertTrue(lst.is_empty())
        self.assertIsNone(lst.tail)

    def test_append_and_prepend(self):
        lst = LinkedList()
        lst.append(2)
        lst.append(3)
        lst.prepend(1)
        self.assertEqual(lst.to_list(), [1, 2, 3])

    def test_duplicates_remove_first_only(self):
        """Təkrarlanan açarlar: yalnız ilk uyğun element silinir."""
        lst = LinkedList()
        for value in [4, 2, 4, 4]:
            lst.append(value)
        lst.remove(4)
        self.assertEqual(lst.to_list(), [2, 4, 4])
        self.assertEqual(lst.find(4), 1)

    def test_negative_and_zero_values(self):
        """Mənfi və sıfır dəyərlər."""
        lst = LinkedList()
        for value in [-5, 0, 3, -1]:
            lst.append(value)
        self.assertEqual(lst.find(0), 1)
        self.assertEqual(lst.find(-1), 3)
        lst.remove(0)
        self.assertEqual(lst.to_list(), [-5, 3, -1])

    def test_remove_tail_updates_tail(self):
        """Sonuncu elementi siləndən sonra append düzgün işləməlidir."""
        lst = LinkedList()
        for value in [1, 2, 3]:
            lst.append(value)
        lst.remove(3)
        lst.append(9)
        self.assertEqual(lst.to_list(), [1, 2, 9])

    def test_reverse(self):
        lst = LinkedList()
        for value in [1, 2, 3, 4]:
            lst.append(value)
        lst.reverse()
        self.assertEqual(lst.to_list(), [4, 3, 2, 1])
        lst.append(0)                       # tail düzgün qurulubmu?
        self.assertEqual(lst.to_list(), [4, 3, 2, 1, 0])

    def test_reverse_empty_and_single(self):
        empty = LinkedList()
        empty.reverse()
        self.assertEqual(empty.to_list(), [])
        single = LinkedList()
        single.append(1)
        single.reverse()
        self.assertEqual(single.to_list(), [1])


if __name__ == "__main__":
    unittest.main()
