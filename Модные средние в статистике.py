items = input().split()
numbers = []
for x in items:
    numbers.append(int(x))

# Сортируем список для поиска медианы
numbers.sort()

# Медиана (т.к.чисел нечетно, берем то, что ровно посередине)
median = numbers[len(numbers) // 2]

# Мода (самое частое число)
mode = numbers[0]
max_count = 0

for x in numbers:
    current_count = numbers.count(x)
    if current_count > max_count:
        max_count = current_count
        mode = x

print(median, mode)