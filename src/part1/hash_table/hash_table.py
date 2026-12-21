"""
Mövzu 3 (axtarış / heş strukturu): Heş Cədvəli (Hash Table).

Kollizyaları "chaining" (zəncirvarı) üsulu ilə həll edirik:
hər "bucket" (xana) bir siyahıdır və eyni xanaya düşən cütlər orada saxlanır.
Yük əmsalı (load factor) 0.75-i keçəndə cədvəl 2 dəfə böyüdülür və
bütün cütlər yenidən yerləşdirilir (rehash).

Açar tipləri: tam ədəd (int) və mətn (str).
"""


class HashTable:

    def __init__(self, capacity=8):
        self.capacity = capacity
        self.buckets = [[] for _ in range(capacity)]  # Hər xana: [(açar, dəyər), ...]
        self.size = 0

    def __len__(self):
        return self.size

    def _hash(self, key):
        """Açarı 0..capacity-1 aralığında indeksə çevirir."""
        if isinstance(key, int):
            return abs(key) % self.capacity      # abs: mənfi açarlar üçün
        # Mətn üçün: hər simvolun kodunu 31-ə vurub toplayırıq (polinomial heş)
        hash_value = 0
        for char in str(key):
            hash_value = (hash_value * 31 + ord(char)) % self.capacity
        return hash_value

    def put(self, key, value):
        """Açar-dəyər cütü əlavə edir; açar varsa dəyəri yeniləyir. Orta O(1)"""
        bucket = self.buckets[self._hash(key)]
        for index, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                bucket[index] = (key, value)     # Mövcud açarı yenilə
                return
        bucket.append((key, value))
        self.size += 1
        if self.size / self.capacity > 0.75:     # Yük əmsalı yüksəkdir
            self._resize()

    def get(self, key, default=None):
        """Açara uyğun dəyəri qaytarır, yoxdursa `default`. Orta O(1)"""
        bucket = self.buckets[self._hash(key)]
        for existing_key, value in bucket:
            if existing_key == key:
                return value
        return default

    def contains(self, key):
        """Açar cədvəldə varsa True. Orta O(1)"""
        bucket = self.buckets[self._hash(key)]
        for existing_key, _ in bucket:
            if existing_key == key:
                return True
        return False

    def remove(self, key):
        """Açarı silir. Silindisə True, tapılmadısa False. Orta O(1)"""
        bucket = self.buckets[self._hash(key)]
        for index, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                del bucket[index]
                self.size -= 1
                return True
        return False

    def _resize(self):
        """Tutumu 2 dəfə artırır və bütün cütləri yeni indekslərə köçürür. O(n)"""
        old_buckets = self.buckets
        self.capacity *= 2
        self.buckets = [[] for _ in range(self.capacity)]
        for bucket in old_buckets:
            for key, value in bucket:
                self.buckets[self._hash(key)].append((key, value))
