"""
Variant B üçün unit testlər.

İşə salmaq (layihənin ana qovluğundan):
    python -m unittest src.part2.tests.tests -v

Qeyd: yalnız testlərdə nəticəni yoxlamaq üçün Python-un daxili sorted()
funksiyasından "düzgün cavab" kimi istifadə olunur. Alqoritmlərin özündə
heç bir hazır çeşidləmə yoxdur.
"""
import unittest

from src.part2.main import (
    Product,
    insertion_sort, merge_sort, quick_sort,
    find_price_range,
    is_sorted_by_price, count_stability_violations,
    make_products, INPUT_TYPES,
)

ALL_SORTS = {
    "insertion": insertion_sort,
    "merge": merge_sort,
    "quick": quick_sort,
}
STABLE_SORTS = {"insertion": insertion_sort, "merge": merge_sort}


def make_list(prices):
    """Qiymətlər siyahısından məhsul siyahısı qurur (position = indeks)."""
    return [Product(f"P{i}", price, 5.0, position=i) for i, price in enumerate(prices)]


def prices_of(products):
    return [p.price for p in products]


class TestAllSortsCorrectness(unittest.TestCase):
    """Hər üç alqoritm eyni ssenarilərdə düzgün çeşidləməlidir."""

    def check(self, prices):
        for name, sort_function in ALL_SORTS.items():
            with self.subTest(algorithm=name, prices=prices):
                result = sort_function(make_list(prices))
                self.assertEqual(prices_of(result), sorted(prices))

    def test_empty(self):
        """Boş struktur."""
        self.check([])

    def test_single_element(self):
        """Tək element."""
        self.check([42])

    def test_duplicate_keys(self):
        """Təkrarlanan açarlar."""
        self.check([5, 3, 5, 1, 3, 5])

    def test_negative_and_zero(self):
        """Mənfi və sıfır dəyərlər."""
        self.check([0, -10, 7, -3, 0, 2])

    def test_already_sorted(self):
        """Artıq sıralanmış massiv."""
        self.check([1, 2, 3, 4, 5, 6])

    def test_reverse_sorted(self):
        """Tərs sıralanmış massiv."""
        self.check([9, 8, 7, 6, 5, 4])

    def test_original_list_not_modified(self):
        """Giriş siyahısı dəyişməməlidir."""
        for name, sort_function in ALL_SORTS.items():
            with self.subTest(algorithm=name):
                products = make_list([3, 1, 2])
                sort_function(products)
                self.assertEqual(prices_of(products), [3, 1, 2])


class TestStability(unittest.TestCase):

    def test_stable_algorithms_keep_order_of_equal_prices(self):
        """Insertion və Merge Sort qiyməti eyni olan məhsulların sırasını qorumalıdır."""
        for name, sort_function in STABLE_SORTS.items():
            for input_type in INPUT_TYPES:
                with self.subTest(algorithm=name, input=input_type):
                    products = make_products(500, input_type)
                    result = sort_function(products)
                    self.assertTrue(is_sorted_by_price(result))
                    self.assertEqual(count_stability_violations(result), 0)

    def test_simple_stability_example(self):
        """Əl ilə nümunə: eyni qiymətli A, B, C məhsulları sırasını saxlamalıdır."""
        products = [
            Product("A", 10, 5.0, 0),
            Product("B", 5, 4.0, 1),
            Product("C", 10, 3.0, 2),
            Product("D", 5, 2.0, 3),
        ]
        for name, sort_function in STABLE_SORTS.items():
            with self.subTest(algorithm=name):
                result = sort_function(products)
                self.assertEqual([p.name for p in result], ["B", "D", "A", "C"])

    def test_quick_sort_is_sorted_even_if_unstable(self):
        """Quick Sort sabit deyil, amma nəticə həmişə düzgün çeşidlənir."""
        for input_type in INPUT_TYPES:
            with self.subTest(input=input_type):
                result = quick_sort(make_products(500, input_type))
                self.assertTrue(is_sorted_by_price(result))

    def test_quick_sort_breaks_stability(self):
        """Quick Sort sabit olmadığını təsdiq edir: təsadüfi girişdə pozuntu olur."""
        result = quick_sort(make_products(2000, "random"))
        self.assertGreater(count_stability_violations(result), 0)


class TestPriceRangeSearch(unittest.TestCase):

    def setUp(self):
        self.products = merge_sort(make_list([10, 20, 20, 30, 40, 50]))

    def test_normal_range(self):
        result = find_price_range(self.products, 20, 40)
        self.assertEqual(prices_of(result), [20, 20, 30, 40])

    def test_range_without_matches(self):
        self.assertEqual(find_price_range(self.products, 31, 39), [])

    def test_range_covers_everything(self):
        self.assertEqual(len(find_price_range(self.products, 0, 1000)), 6)

    def test_inverted_range(self):
        self.assertEqual(find_price_range(self.products, 40, 20), [])

    def test_empty_list(self):
        self.assertEqual(find_price_range([], 1, 10), [])


if __name__ == "__main__":
    unittest.main()
