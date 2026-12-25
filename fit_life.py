# Программа Fitlife
print("=" * 40 + "\n")
print("         Приветствую в Fitlife")
print("\n" + "=" * 40)

# Шаг 1: Задаем переменные
water_per_ml = 30
water_per_l = 1000

# Шаг 2: Спрашиваем имя
user_name = input("Как вас зовут? ")

# Шаг 3: Спрашиваем возраст
user_age = input("Сколько вам лет? ")
user_age = int(user_age)

# Шаг 4: Спрашиваем вес
user_wieght = input("Какой у вас вес?(Исп. точку 55.5, а не запятую: 55,5) ")
user_wieght = float(user_wieght)

# Шаг 5: Спрашиваем рост
user_hight = input("Какой у вас рост?(Исп. точку 1.8, а не запятую: 1,8) ")
user_hight = float(user_hight)

# Шаг 6: Вычисляем ИМТ
user_bmi = round(user_wieght / (user_hight ** 2), 1)

# Шаг 7: Вычесляем рекомендуемую норму воды
water_ml = user_wieght * water_per_ml
water_l = round(water_ml / water_per_l, 1)

# Шаг 7: Выводим итоговый результат
print("=" * 40 + "\n")
print(f"Отчет для пользователя: {user_name} ({user_age} г.)")
print(f"Твой Индекс Массы Тела: {user_bmi}")
print(f"Рекомендуемая норма воды: {water_l} л. в день")
print("\n" + "=" * 40 + "\n")
print("     Расчет окончен. Будьте здоровы!")
print("\n" + "=" * 40)
