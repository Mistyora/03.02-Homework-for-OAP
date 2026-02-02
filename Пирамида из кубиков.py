n = int(input())

for _ in range(n):
    line = input().split()
    cubes = []
    for item in line:
        cubes.append(int(item))

    pyramid = []
    possible = True

    # Используем два указателя: на начало и на конец списка
    left = 0
    right = len(cubes) - 1

    last_val = 10 ** 18 # Для хранения размера последнего кубика
    # В начале ставим очень большое число

    while left <= right:
        # Выбираем больший из крайних кубиков
        if cubes[left] >= cubes[right]:
            current = cubes[left]
            left += 1
        else:
            current = cubes[right]
            right -= 1

        # Проверяем, можно ли положить этот кубик
        if current <= last_val:
            pyramid.append(current)
            last_val = current
        else:
            possible = False
            break

    if possible:
        print(*pyramid)
    else:
        print("НЕТ")