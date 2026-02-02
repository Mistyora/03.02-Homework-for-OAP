text = input().lower()  # переводим строку в нижний регистр
max_count = 0

for char in text:
    # Считаем, сколько раз текущий символ встречается в строке
    current_count = text.count(char)
    if current_count > max_count:
        max_count = current_count

print(max_count)