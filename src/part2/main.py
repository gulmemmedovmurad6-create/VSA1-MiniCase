"""
Variant B: E-Ticarət Platformasında Məhsul Axtarışı və Çeşidləmə Mühərriki.

Bu faylda bütün mühərrik var (hazır çeşidləmə/axtarış kitabxanası istifadə olunmur):
  1. Product            - məhsul sinfi
  2. Çeşidləmə          - Insertion Sort, Merge Sort, Quick Sort
  3. Axtarış            - qiymət aralığı axtarışı (ikili axtarış)
  4. Yoxlama            - düzgünlük və sabitlik (stability) yoxlaması
  5. Test məlumatı      - təsadüfi, artan, azalan girişlər
  6. Nümayiş            - python -m src.part2.main

Alqoritmlərin xülasəsi:
    Alqoritm        Sabit?   Vaxt (orta)   Vaxt (ən pis)   Əlavə yaddaş
    Insertion Sort  Bəli     O(n^2)        O(n^2)          O(1)
    Merge Sort      Bəli     O(n log n)    O(n log n)      O(n)
    Quick Sort      Xeyr     O(n log n)    O(n^2)          O(log n)
"""
import random


# ===========================================================================
# 1. MƏHSUL SİNFİ
# ===========================================================================

class Product:
    """
    Onlayn mağazadakı bir məhsul.

    position: məhsulun GİRİŞ siyahısındakı sırası. Çeşidləmədən sonra
    sabitliyi (stability) yoxlamaq üçün istifadə olunur: qiyməti eyni olan
    məhsullar çıxışda da eyni nisbi sıra ilə qalmalıdır.
    """

    def __init__(self, name, price, rating, position=0):
        self.name = name
        self.price = price
        self.rating = rating
        self.position = position

    def __repr__(self):
        return f"Product({self.name}, qiymət={self.price}, reytinq={self.rating})"


# ===========================================================================
# 2. ÇEŞİDLƏMƏ ALQORİTMLƏRİ
# ===========================================================================

def get_price(product):
    """Susmaya görə çeşidləmə açarı: məhsulun qiyməti."""
    return product.price


# ---------------------------------------------------------------------------
# 1) INSERTION SORT - sabit, kiçik və ya demək olar çeşidlənmiş siyahılar üçün yaxşıdır
# ---------------------------------------------------------------------------
def insertion_sort(items, key=get_price):
    result = list(items)                      # Orijinalı dəyişmirik
    for i in range(1, len(result)):
        current = result[i]
        current_key = key(current)
        j = i - 1
        # Özündən böyük olan elementləri bir addım sağa sürüşdür.
        # ">" (ciddi böyük) işlətdiyimiz üçün bərabər elementlər yerini dəyişmir -> sabitdir.
        while j >= 0 and key(result[j]) > current_key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current               # Elementi doğru yerinə qoy
    return result


# ---------------------------------------------------------------------------
# 2) MERGE SORT - sabit, həmişə O(n log n), amma O(n) əlavə yaddaş istəyir
# ---------------------------------------------------------------------------
def merge_sort(items, key=get_price):
    if len(items) <= 1:
        return list(items)

    middle = len(items) // 2
    left = merge_sort(items[:middle], key)
    right = merge_sort(items[middle:], key)
    return _merge(left, right, key)


def _merge(left, right, key):
    """İki çeşidlənmiş siyahını birləşdirir."""
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        # "<=": bərabər açarlarda SOLDAKI element əvvəl gəlir -> sabitlik
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


# ---------------------------------------------------------------------------
# 3) QUICK SORT - sabit DEYİL, praktikada çox sürətli, yerində (in-place) işləyir
# ---------------------------------------------------------------------------
def quick_sort(items, key=get_price):
    result = list(items)
    _quick_sort(result, 0, len(result) - 1, key)
    return result


def _quick_sort(a, low, high, key):
    """
    a[low..high] hissəsini çeşidləyir.

    İki vacib təkmilləşdirmə:
      * Pivot təsadüfi seçilir -> artan/azalan girişlərdə O(n^2) hala düşmür.
      * 3 hissəyə bölmə (kiçik | bərabər | böyük) -> çoxlu təkrarlanan qiymət
        olanda da sürətlidir (e-ticarətdə qiymətlər tez-tez təkrarlanır).
    """
    while low < high:
        pivot_key = key(a[random.randint(low, high)])

        # 3-tərəfli bölmə (Dutch National Flag):
        #   a[low .. lt-1]   -> pivotdan kiçik
        #   a[lt .. gt]      -> pivota bərabər
        #   a[gt+1 .. high]  -> pivotdan böyük
        lt = low
        i = low
        gt = high
        while i <= gt:
            current_key = key(a[i])
            if current_key < pivot_key:
                a[lt], a[i] = a[i], a[lt]
                lt += 1
                i += 1
            elif current_key > pivot_key:
                a[i], a[gt] = a[gt], a[i]
                gt -= 1
            else:
                i += 1

        # Yalnız KİÇİK tərəfi rekursiv çeşidləyirik, böyüyü dövrlə davam etdiririk.
        # Bu, rekursiyanın dərinliyini O(log n) ilə məhdudlaşdırır.
        if lt - low < high - gt:
            _quick_sort(a, low, lt - 1, key)
            low = gt + 1
        else:
            _quick_sort(a, gt + 1, high, key)
            high = lt - 1


# ===========================================================================
# 3. QİYMƏT ARALIĞI AXTARIŞI
# ===========================================================================

def lower_bound(sorted_products, price):
    """Qiyməti >= price olan İLK məhsulun indeksi (yoxdursa len). O(log n)"""
    low = 0
    high = len(sorted_products)
    while low < high:
        middle = (low + high) // 2
        if sorted_products[middle].price < price:
            low = middle + 1
        else:
            high = middle
    return low


def upper_bound(sorted_products, price):
    """Qiyməti > price olan İLK məhsulun indeksi (yoxdursa len). O(log n)"""
    low = 0
    high = len(sorted_products)
    while low < high:
        middle = (low + high) // 2
        if sorted_products[middle].price <= price:
            low = middle + 1
        else:
            high = middle
    return low


def find_price_range(sorted_products, min_price, max_price):
    """
    Qiyməti [min_price, max_price] aralığında olan məhsulları qaytarır.
    Siyahı qiymətə görə ARTAN çeşidlənmiş olmalıdır.
    """
    if min_price > max_price:
        return []
    start = lower_bound(sorted_products, min_price)
    end = upper_bound(sorted_products, max_price)
    return sorted_products[start:end]


# ===========================================================================
# 4. DÜZGÜNLÜK VƏ SABİTLİK YOXLAMASI
# ===========================================================================

def is_sorted_by_price(products):
    """Siyahı qiymətə görə artan sıradadırmı?"""
    for i in range(1, len(products)):
        if products[i - 1].price > products[i].price:
            return False
    return True


def count_stability_violations(products):
    """
    Sabitlik pozuntularının sayı.

    Qonşu iki məhsulun qiyməti eynidirsə, onlar giriş siyahısındakı sıra ilə
    (position artan) durmalıdır. Əks halda sabitlik pozulub.
    0 qaytarırsa -> alqoritm bu girişdə sabit işləyib.
    """
    violations = 0
    for i in range(1, len(products)):
        same_price = products[i - 1].price == products[i].price
        order_broken = products[i - 1].position > products[i].position
        if same_price and order_broken:
            violations += 1
    return violations


# ===========================================================================
# 5. TEST MƏLUMATI
# ===========================================================================

INPUT_TYPES = ["random", "ascending", "descending"]
MAX_PRICE = 200  # Qiymətlər 1..200: çoxlu təkrar olur, sabitliyi yoxlamaq üçün lazımdır


def make_products(n, input_type="random", seed=42):
    """
    n sayda məhsul yaradır.

    Giriş siyahısı əvvəlcə REYTİNQə görə azalan sıralanır (məsələ şərtindəki
    "əvvəlki reytinq sırası"). Sonra input_type-a görə:
      "random"     - qiymətlər təsadüfi sıradadır
      "ascending"  - qiymətə görə artan sıralanıb
      "descending" - qiymətə görə azalan sıralanıb
    (artan/azalan sıralamada da stabil merge sort işlədirik ki, bərabər
    qiymətlərdə reytinq sırası pozulmasın).
    """
    rng = random.Random(seed)  # seed: hər dəfə eyni nəticə almaq üçün
    products = []
    for i in range(n):
        price = rng.randint(1, MAX_PRICE)
        rating = round(rng.uniform(1.0, 5.0), 2)
        products.append(Product(f"Mehsul-{i}", price, rating))

    products = merge_sort(products, key=lambda p: -p.rating)

    if input_type == "ascending":
        products = merge_sort(products, key=lambda p: p.price)
    elif input_type == "descending":
        products = merge_sort(products, key=lambda p: -p.price)
    elif input_type != "random":
        raise ValueError(f"Naməlum giriş tipi: {input_type}")

    # Son giriş sırasını yadda saxla (sabitlik yoxlaması bunu istifadə edir)
    for index, product in enumerate(products):
        product.position = index
    return products


# ===========================================================================
# 6. NÜMAYİŞ
# ===========================================================================

def main():
    products = make_products(12, "random")
    print("Giriş siyahısı (reytinqə görə azalan):")
    for p in products:
        print(f"  {p.name:10} qiymət={p.price:4}  reytinq={p.rating}")

    sorted_products = merge_sort(products)
    print("\nQiymətə görə çeşidlənmiş (Merge Sort, sabit):")
    for p in sorted_products:
        print(f"  {p.name:10} qiymət={p.price:4}  reytinq={p.rating}")

    found = find_price_range(sorted_products, 50, 120)
    print(f"\nQiyməti 50-120 aralığında olan məhsullar ({len(found)} ədəd):")
    for p in found:
        print(f"  {p.name:10} qiymət={p.price:4}")


if __name__ == "__main__":
    main()
