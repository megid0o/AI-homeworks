# 1
numbers = [4, 7, 12, 5, 8, 20, 3]
total_sum = 0
for num in numbers:
    if num % 2 == 0:
        total_sum += num
print(total_sum)

# 2
products = {"Хлеб": 150, "Молоко": 450, "Сыр": 1200, "Яблоки": 600}
expensive_item = max(products, key=products.get)
print(expensive_item, products[expensive_item])

# 3
grades = [8, 11, 10, 5, 12, 9, 10, 7]
count = 0
for grade in grades:
    if grade >= 10:
        count += 1
print(count)

# 4
student = {"имя": "Амирхан", "класс": 11, "предмет": "Информатика"}
print(student)

# 5
languages = []
for i in range(3):
    lang = input()
    languages.append(lang)
print(languages)
print(len(languages))