"""
Mövzu 2 (rekursiv çeşidləmə alqoritmi): Merge Sort.

Fikir "böl və hökm sür" (divide and conquer) prinsipinə əsaslanır:
  1. Massivi ortadan iki yarıya böl.
  2. Hər yarını rekursiv olaraq çeşidlə.
  3. İki çeşidlənmiş yarını birləşdir (merge).

Alqoritm sabitdir (stable): bərabər elementlərin ilkin sırası qorunur.
"""


def merge(left, right):
    """İki çeşidlənmiş siyahını bir çeşidlənmiş siyahıya birləşdirir. O(n)"""
    result = []
    i = 0  # left üçün göstərici
    j = 0  # right üçün göstərici

    while i < len(left) and j < len(right):
        # "<=" işlətdiyimiz üçün bərabər elementlərdə solun elementi əvvəl gəlir.
        # Məhz bu, alqoritmi sabit edir.
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Qalan elementləri əlavə et (yalnız biri boş deyil)
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(numbers):
    """Siyahının çeşidlənmiş YENİ nüsxəsini qaytarır. O(n log n)"""
    # Baza hal: 0 və ya 1 elementli siyahı artıq çeşidlənmişdir
    if len(numbers) <= 1:
        return list(numbers)

    middle = len(numbers) // 2
    left_sorted = merge_sort(numbers[:middle])
    right_sorted = merge_sort(numbers[middle:])
    return merge(left_sorted, right_sorted)
