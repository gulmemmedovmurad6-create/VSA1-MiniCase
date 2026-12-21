"""Heş cədvəli üçün unit testlər."""
import unittest

from src.part1.hash_table.hash_table import HashTable


class TestHashTable(unittest.TestCase):

    def test_empty(self):
        """Boş struktur."""
        table = HashTable()
        self.assertEqual(len(table), 0)
        self.assertIsNone(table.get("yoxdur"))
        self.assertFalse(table.contains(1))
        self.assertFalse(table.remove(1))

    def test_single_element(self):
        """Tək element."""
        table = HashTable()
        table.put("A123", "Əli")
        self.assertEqual(table.get("A123"), "Əli")
        self.assertEqual(len(table), 1)

    def test_duplicate_key_updates_value(self):
        """Təkrarlanan açar: dəyər yenilənir, ölçü artmır."""
        table = HashTable()
        table.put(10, "a")
        table.put(10, "b")
        self.assertEqual(table.get(10), "b")
        self.assertEqual(len(table), 1)

    def test_negative_and_zero_keys(self):
        """Mənfi və sıfır açarlar."""
        table = HashTable()
        table.put(0, "sifir")
        table.put(-7, "menfi")
        self.assertEqual(table.get(0), "sifir")
        self.assertEqual(table.get(-7), "menfi")

    def test_collisions(self):
        """8 tutumda 1, 9 və 17 eyni xanaya düşür (kollizya)."""
        table = HashTable(capacity=8)
        table.put(1, "a")
        table.put(9, "b")
        table.put(17, "c")
        self.assertEqual(table.get(1), "a")
        self.assertEqual(table.get(9), "b")
        self.assertEqual(table.get(17), "c")

    def test_remove(self):
        table = HashTable()
        table.put("x", 1)
        self.assertTrue(table.remove("x"))
        self.assertFalse(table.contains("x"))
        self.assertEqual(len(table), 0)

    def test_resize_keeps_all_data(self):
        """Çox element əlavə olunanda cədvəl böyüyür, məlumat itmir."""
        table = HashTable(capacity=4)
        for i in range(100):
            table.put(i, i * 2)
        self.assertEqual(len(table), 100)
        self.assertGreater(table.capacity, 4)
        for i in range(100):
            self.assertEqual(table.get(i), i * 2)


if __name__ == "__main__":
    unittest.main()
