import numpy as np

hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

print("Задание 1")
print("hours:", hours)
print("shape:", hours.shape)
print("ndim:", hours.ndim)
print("size:", hours.size)
print("dtype:", hours.dtype)

print("\nЗадание 2")
print("Третий элемент:", hours[2])
print("Последний элемент:", hours[-1])
print("Индексы 2–5:", hours[2:6])
print("Каждый второй элемент:", hours[::2])
print("Обратный порядок:", hours[::-1])

temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print("\nЗадание 3")
print("shape:", temperatures.shape)
print("ndim:", temperatures.ndim)
print("size:", temperatures.size)
print("Вторая строка, третий столбец:", temperatures[1, 2])
print("Первая строка:", temperatures[0])
print("Последний столбец:", temperatures[:, -1])
print("Первые две строки без первого столбца:\n", temperatures[:2, 1:])
center = temperatures[:2, 1:3]
print("Центральный фрагмент:\n", center)
print("shape:", center.shape)

matrix = np.arange(1, 26).reshape(5, 5)
fragments = [
    ("Первые три строки", matrix[:3, :]),
    ("Последние две строки", matrix[-2:, :]),
    ("Первые два столбца", matrix[:, :2]),
    ("Строки 1–3, столбцы 2–4", matrix[1:4, 2:5]),
    ("Правый нижний угол", matrix[-2:, -2:]),
]

print("\nЗадание 4")
for title, fragment in fragments:
    print(title)
    print(fragment)
    print("shape:", fragment.shape)

changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[::2] = -1

changed_matrix = matrix.copy()
changed_matrix[1:2, :] = 0
changed_matrix[:, -1:] = -1
changed_matrix[1:4, 1:4] = 100

print("\nЗадание 5")
print("Изменённый hours:", changed_hours)
print("Исходный hours:", hours)
print("Изменённая матрица:\n", changed_matrix)
print("Исходная матрица:\n", matrix)

numbers = np.arange(12)
table = numbers.reshape(3, 4)
transposed = table.T

print("\nЗадание 6")
print("numbers.shape:", numbers.shape)
print("table.shape:", table.shape)
print("transposed.shape:", transposed.shape)
