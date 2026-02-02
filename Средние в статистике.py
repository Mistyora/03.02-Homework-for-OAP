items = input().split()
numbers = []
for x in items:
    numbers.append(float(x))

n = len(numbers)

# Среднее арифметическое
average = sum(numbers) / n

# Медиана
numbers.sort()  # Сортируем список
if n % 2 != 0:
    # Если нечетно, берем то, что ровно посередине
    median = numbers[n // 2]
else:
    # Если четно, берем среднее двух центральных
    median = (numbers[n // 2 - 1] + numbers[n // 2]) / 2

print(average, median)