import random
import time


# генерация наборов данных

def gen_random(n):
    res = []
    for i in range(n):
        res.append(random.randint(1, n))
    return res


def gen_almost(n):
    res = list(range(n))
    k = n // 20
    if k < 1:
        k = 1
    for i in range(k):
        a = random.randint(0, n - 1)
        b = random.randint(0, n - 1)
        res[a], res[b] = res[b], res[a]
    return res


def gen_dups(n):
    res = []
    for i in range(n):
        res.append(random.randint(1, 15))
    return res


def gen_zipf(n):
    vals = []
    w = []
    for i in range(1, 101):
        vals.append(i)
        w.append(1 / (i ** 1.2))
    return random.choices(vals, weights=w, k=n)


# вспомогательные функции для сортировок

def merge(left, right):
    res = []
    i = 0
    j = 0
    cnt = 0
    while i < len(left) and j < len(right):
        cnt += 1
        if left[i] <= right[j]:
            res.append(left[i])
            i += 1
        else:
            res.append(right[j])
            j += 1
    res.extend(left[i:])
    res.extend(right[j:])
    return res, cnt


def ins_sort(a, l, r):
    cnt = 0
    for i in range(l + 1, r + 1):
        x = a[i]
        j = i - 1
        while j >= l:
            cnt += 1
            if a[j] > x:
                a[j + 1] = a[j]
                j -= 1
            else:
                break
        a[j + 1] = x
    return cnt


def sift(a, n, i):
    cnt = 0
    cur = i
    while True:
        l = 2 * cur + 1
        r = 2 * cur + 2
        mx = cur
        if l < n:
            cnt += 1
            if a[l] > a[mx]:
                mx = l
        if r < n:
            cnt += 1
            if a[r] > a[mx]:
                mx = r
        if mx != cur:
            a[cur], a[mx] = a[mx], a[cur]
            cur = mx
        else:
            break
    return cnt


# основные алгоритмы сортировки

def qsort(a):
    if len(a) <= 1:
        return a[:], 0
    p = a[len(a) // 2]
    less = []
    eq = []
    more = []
    cnt = 0
    for x in a:
        cnt += 1
        if x < p:
            less.append(x)
        else:
            cnt += 1
            if x > p:
                more.append(x)
            else:
                eq.append(x)
    l_res, c1 = qsort(less)
    r_res, c2 = qsort(more)
    return l_res + eq + r_res, cnt + c1 + c2


def mergesort(a):
    if len(a) <= 1:
        return a[:], 0
    mid = len(a) // 2
    l_res, c1 = mergesort(a[:mid])
    r_res, c2 = mergesort(a[mid:])
    res, c3 = merge(l_res, r_res)
    return res, c1 + c2 + c3


def heapsort(a):
    arr = a[:]
    n = len(arr)
    cnt = 0
    # построение максимальной кучи
    for i in range(n // 2 - 1, -1, -1):
        cnt += sift(arr, n, i)
    # извлечение максимумов в конец массива
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        cnt += sift(arr, i, 0)
    return arr, cnt


def timsort(a):
    arr = a[:]
    n = len(arr)
    step = 32
    cnt = 0
    # сортировка небольших блоков вставками
    for i in range(0, n, step):
        r = min(i + step - 1, n - 1)
        cnt += ins_sort(arr, i, r)
    # попарное слияние блоков
    size = step
    while size < n:
        for l in range(0, n, size * 2):
            m = min(l + size, n)
            r = min(l + size * 2, n)
            if m < r:
                part, c = merge(arr[l:m], arr[m:r])
                arr[l:r] = part
                cnt += c
        size *= 2
    return arr, cnt


# замер времени и сравнений

def test_one(func, data):
    arr = data[:]
    t1 = time.perf_counter()
    res, cnt = func(arr)
    t2 = time.perf_counter()
    if res != sorted(data):
        print("Ошибка сортировки!")
    ms = (t2 - t1) * 1000
    return ms, cnt


def main():
    while True:
        print("\nАнализ алгоритмов сортировки")
        print("1 - Запуск эксперимента на сгенерированных данных")
        print("2 - Проверка на своем массиве (контрольный пример)")
        print("0 - Выход")
        cmd = input("Выберите пункт: ")

        if cmd == "0":
            print("Выход из программы.")
            break

        elif cmd == "1":
            n = int(input("Введите размер массива (например, 5000): "))
            random.seed(42)

            sets = [
                ("Случайные данные", gen_random(n)),
                ("Почти упорядоченные", gen_almost(n)),
                ("Много дубликатов", gen_dups(n)),
                ("Распределение Ципфа", gen_zipf(n)),
            ]

            for name, data in sets:
                print("\nНабор:", name, "(n =", n, ")")

                t, c = test_one(qsort, data)
                print("Быстрая:      ", round(t, 2), "мс | сравнений:", c)

                t, c = test_one(mergesort, data)
                print("Слиянием:     ", round(t, 2), "мс | сравнений:", c)

                t, c = test_one(heapsort, data)
                print("Пирамидальная:", round(t, 2), "мс | сравнений:", c)

                t, c = test_one(timsort, data)
                print("Timsort:      ", round(t, 2), "мс | сравнений:", c)

        elif cmd == "2":
            line = input("Введите числа через пробел: ")
            arr = [int(x) for x in line.split()]
            print("Исходный массив:", arr)

            r, c = qsort(arr)
            print("Быстрая:      ", r, "| сравнений:", c)

            r, c = mergesort(arr)
            print("Слиянием:     ", r, "| сравнений:", c)

            r, c = heapsort(arr)
            print("Пирамидальная:", r, "| сравнений:", c)

            r, c = timsort(arr)
            print("Timsort:      ", r, "| сравнений:", c)

        else:
            print("Неизвестная команда, попробуйте еще раз.")


if __name__ == "__main__":
    main()
