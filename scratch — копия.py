import random
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


def bubble_sort(arr):
    n = len(arr)
    logging.info(f"Начинаем пузырьковую сортировку на массиве длиной {n}.")
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                logging.debug(f"Поменяли {arr[j]} и {arr[j + 1]}.")
    return arr


def selection_sort(arr):
    n = len(arr)
    logging.info(f"Начинаем сортировку выбором на массиве длиной {n}.")
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        logging.debug(f"Поменяли {arr[i]} и {arr[min_idx]}.")
    return arr


def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    logging.info(f"Выбираем опорный элемент {pivot}.")
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)


if __name__ == "__main__":
    # Генерация случайного массива
    array_length = 20
    random_array = [random.randint(1, 100) for _ in range(array_length)]

    print("Исходный массив:", random_array)

    # Пузырьковая сортировка
    logging.info("Запускаем пузырьковую сортировку.")
    bubble_sorted_array = bubble_sort(random_array.copy())
    print("После пузырьковой сортировки:", bubble_sorted_array)

    # Сортировка выбором
    logging.info("Запускаем сортировку выбором.")
    selection_sorted_array = selection_sort(random_array.copy())
    print("После сортировки выбором:", selection_sorted_array)

    # Быстрая сортировка
    logging.info("Запускаем быструю сортировку.")
    quick_sorted_array = quick_sort(random_array.copy())
    print("После быстрой сортировки:", quick_sorted_array)
