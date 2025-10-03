import timeit

# ===== Тексти статей =====
text1 = """
Роль інформаційних систем у сучасному світі зростає з кожним роком. Сучасні системи аналізу даних дозволяють ефективно обробляти великі масиви інформації та отримувати корисні висновки для бізнесу та науки...
"""  # встав повністю текст статті 1

text2 = """
Метою даної роботи є дослідження та програмна реалізація методів і структур даних для побудови бази даних рекомендаційної системи, щоб порівняти ефективність їх використання за затратами часу та пам’яті...
"""  # встав повністю текст статті 2

# ===== Підрядки для пошуку =====
substring_existing = "даних"  # приклад підрядка, що точно є в обох текстах
substring_fake = "xyz123abc"  # вигаданий підрядок

# ===== Алгоритми пошуку =====

# --- Алгоритм Кнута-Морріса-Пратта (KMP) ---
def kmp_search(text, pattern):
    def build_lps(pattern):
        lps = [0]*len(pattern)
        length = 0
        i = 1
        while i < len(pattern):
            if pattern[i] == pattern[length]:
                length += 1
                lps[i] = length
                i += 1
            else:
                if length:
                    length = lps[length-1]
                else:
                    lps[i] = 0
                    i += 1
        return lps

    lps = build_lps(pattern)
    i = j = 0
    while i < len(text):
        if pattern[j] == text[i]:
            i += 1
            j += 1
        if j == len(pattern):
            return i - j
        elif i < len(text) and pattern[j] != text[i]:
            if j != 0:
                j = lps[j-1]
            else:
                i += 1
    return -1

# --- Алгоритм Рабіна-Карпа ---
def rabin_karp_search(text, pattern, base=256, mod=101):
    m, n = len(pattern), len(text)
    if m > n: return -1
    p_hash = t_hash = 0
    h = 1
    for i in range(m-1):
        h = (h * base) % mod
    for i in range(m):
        p_hash = (base*p_hash + ord(pattern[i])) % mod
        t_hash = (base*t_hash + ord(text[i])) % mod
    for i in range(n - m + 1):
        if p_hash == t_hash:
            if text[i:i+m] == pattern:
                return i
        if i < n - m:
            t_hash = (t_hash - ord(text[i])*h) * base + ord(text[i+m])
            t_hash %= mod
            if t_hash < 0: t_hash += mod
    return -1

# --- Алгоритм Боєра-Мура (спрощена версія) ---
def boyer_moore_search(text, pattern):
    m, n = len(pattern), len(text)
    if m == 0: return 0
    bad_char = {c: i for i, c in enumerate(pattern)}
    s = 0
    while s <= n - m:
        j = m - 1
        while j >= 0 and pattern[j] == text[s+j]:
            j -= 1
        if j < 0:
            return s
        else:
            s += max(1, j - bad_char.get(text[s+j], -1))
    return -1

# ===== Функція для вимірювання часу =====
def measure_time(algorithm, text, pattern):
    t = timeit.timeit(lambda: algorithm(text, pattern), number=10)
    return t

# ===== Вимірювання часу =====
algorithms = [("KMP", kmp_search), ("Rabin-Karp", rabin_karp_search), ("Boyer-Moore", boyer_moore_search)]
texts = [("Стаття 1", text1), ("Стаття 2", text2)]
substrings = [("існуючий", substring_existing), ("вигаданий", substring_fake)]

for text_name, text in texts:
    print(f"\n=== {text_name} ===")
    for sub_name, substring in substrings:
        print(f"Підрядок: {sub_name}")
        for alg_name, alg in algorithms:
            t = measure_time(alg, text, substring)
            print(f"{alg_name}: {t:.6f} секунд")
