"""
Empirik performans ölçməsi (Variant B).

İşə salmaq (layihənin ana qovluğundan):
    python -m src.part2.tests.benchmark

Hər alqoritm (Insertion / Merge / Quick) hər giriş tipi (təsadüfi / artan / azalan)
və hər N üçün ölçülür. Nəticə results/benchmark_sorting.csv faylına yazılır.
Qrafik üçün sonra:  python -m src.part2.tests.charts
"""
import csv
import gc
import os
import random
import statistics
import time

from src.part2.main import (
    insertion_sort, merge_sort, quick_sort,
    make_products, INPUT_TYPES,
    is_sorted_by_price, count_stability_violations,
)

ALGORITHMS = {
    "Insertion Sort": insertion_sort,
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort,
}

SIZES = [100, 500, 1000, 2000, 5000, 10000, 20000, 50000, 100000]
INSERTION_MAX_N = 10000   # Insertion Sort O(n^2)-dir: bundan böyük N Python-da çox uzun çəkir
REPEATS = 5               # Hər ölçməni 5 dəfə təkrarlayıb median götürürük

RESULTS_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "..", "results")
CSV_PATH = os.path.join(RESULTS_DIR, "benchmark_sorting.csv")


def measure(sort_function, products):
    """Çeşidləmə müddətini millisaniyə ilə ölçür (median). Son nəticəni də qaytarır."""
    times = []
    result = None
    for _ in range(REPEATS):
        gc.collect()      # Zibil yığıcını əvvəlcədən işə sal ki, ölçmənin ortasında işə düşməsin
        gc.disable()
        start = time.perf_counter()
        result = sort_function(products)
        end = time.perf_counter()
        gc.enable()
        times.append((end - start) * 1000)
    return statistics.median(times), result


def run_benchmark():
    random.seed(1)  # Quick Sort-un təsadüfi pivotu üçün: təkrarlanan nəticə
    rows = []
    for input_type in INPUT_TYPES:
        for n in SIZES:
            products = make_products(n, input_type)
            for name, sort_function in ALGORITHMS.items():
                if name == "Insertion Sort" and n > INSERTION_MAX_N:
                    continue
                time_ms, result = measure(sort_function, products)
                assert is_sorted_by_price(result), f"{name} səhv çeşidlədi!"
                violations = count_stability_violations(result)
                rows.append({
                    "algorithm": name,
                    "input_type": input_type,
                    "n": n,
                    "time_ms": round(time_ms, 3),
                    "stability_violations": violations,
                })
                print(f"{input_type:10} N={n:<7} {name:15} {time_ms:12.3f} ms   pozuntu={violations}")
    return rows


def save_csv(rows, path):
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    os.makedirs(RESULTS_DIR, exist_ok=True)
    save_csv(run_benchmark(), CSV_PATH)
    print("\nNəticələr yazıldı:", os.path.normpath(CSV_PATH))
