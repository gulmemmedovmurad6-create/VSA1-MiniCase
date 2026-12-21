# Verilənlər Strukturu və Alqoritmlər: Fərdi Portfolio və Mini-Case (Variant B)

Fənn üzrə fərdi tətbiqi portfolio və mini-case layihəsi. Bütün kod **Python 3**-də yazılıb və
hazır çeşidləmə/axtarış kitabxanalarından (`sorted`, `list.sort`, `heapq`, `bisect` və s.) istifadə etmir.

Tam hesabat: [Final-Report.pdf](Final-Report.pdf) (Word versiyası: [Final-Report.docx](Final-Report.docx))

## Struktur

```
├── src/
│   ├── part1/                 I Hissə: Praktik kodlaşdırma portfoliosu
│   │   ├── linked_list/       Birtərəfli əlaqəli siyahı (xətti struktur)
│   │   ├── merge_sort/        Merge Sort (rekursiv çeşidləmə)
│   │   ├── hash_table/        Heş cədvəli, chaining (heş strukturu)
│   │   ├── bst/               İkili axtarış ağacı (qeyri-xətti struktur)
│   │   └── tests/             Hər mövzu üçün unit testlər
│   └── part2/                 II Hissə: Mini-Case, Variant B
│       ├── main.py            Bütün mühərrik: Insertion/Merge/Quick Sort, qiymət aralığı axtarışı
│       └── tests/             tests.py, benchmark.py, charts.py
├── results/                   benchmark_sorting.csv, chart_runtime_inputs.png
├── Final-Report.pdf / .docx   Hesabat (5 bölmə)
└── requirements.txt
```

## Mini-Case (Variant B)

E-ticarət platformasında məhsulların qiymətə görə **sabit** (stable) çeşidlənməsi və qiymət aralığında axtarış.
Insertion Sort, Merge Sort və Quick Sort təsadüfi, artan və azalan girişlərdə müqayisə edilib.

![Performans qrafiki](results/chart_runtime_inputs.png)

## İşə salmaq

Bütün əmrləri layihənin **ana qovluğundan** (README.md olan yerdən) işə salın.

```bash
pip install -r requirements.txt        # yalnız qrafik üçün (matplotlib)

# Bütün unit testlər (45 test)
python -m unittest discover -s src -t . -p "test*.py" -v

# Kiçik nümayiş
python -m src.part2.main

# Performans ölçməsi və qrafik (təxminən 1 dəqiqə) -> results/ qovluğuna yazır
python -m src.part2.tests.benchmark
python -m src.part2.tests.charts
```

## AI Şəffaflıq Bəyanatı

Bu layihənin hazırlanmasında süni intellekt vasitəsi **Claude (Anthropic)** istifadə edilib. Kod (I və II Hissə), unit testlər, benchmark və qrafik skriptləri, ölçmə nəticələri və hesabatın mətni Claude tərəfindən hazırlanıb. Mərhələlər və istifadə olunan sorğu hesabatın 5.2 bölməsində ([Final-Report.pdf](Final-Report.pdf)) göstərilib.
