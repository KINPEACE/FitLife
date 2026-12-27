# Программа Fitlife
# Шаг 1: Задаем переменные
MAGIC_NUMBER = 40
TITLE_SCENERY_LINE_UP = "=" * MAGIC_NUMBER + "\n"
TITLE_SCENERY_LINE_DOWN = "\n" + "=" * MAGIC_NUMBER
WATER_PER_ML = 30
WATER_PER_L = 1000
CENTER_SCENERY_LINE = "=" * MAGIC_NUMBER + "\n"
FOOTR_SCENERY_LINE_UP = "\n" + "=" * MAGIC_NUMBER + "\n"
FOOTR_SCENERY_LINE_DOWN = "\n" + "=" * MAGIC_NUMBER

# Шаг 2: Выводим приветствие
print(TITLE_SCENERY_LINE_UP)
print("         Приветствую в Fitlife")
print(TITLE_SCENERY_LINE_DOWN)

# Шаг 3: Спрашиваем имя
user_name = input("Как вас зовут? ")

# Шаг 4: Спрашиваем возраст
while True:
    try:
        user_age = int(input("Сколько вам лет? "))
        break
    except ValueError:
        print("---Это не число. Попробуйте снова.---")

# Шаг 5: Спрашиваем вес
while True:
    try:
        user_wieght = float(input("Какой у вас вес? "))
        break
    except ValueError:
        print("---Пишите цифрами, исп. точку 55.5, а не запятую: 55,5---")

# Шаг 6: Спрашиваем рост
while True:
    try:
        user_hight = float(input("Какой у вас рост? "))
        break
    except ValueError:
        print("---Пишите цифрами, исп. точку 1.8, а не запятую: 1,8---")


# Шаг 7: Вычисляем ИМТ
user_bmi = round(user_wieght / (user_hight ** 2), 1)

# Шаг 8: Вычесляем рекомендуемую норму воды
water_ml = user_wieght * WATER_PER_ML
water_l = round(water_ml / WATER_PER_L, 1)

# Шаг 9: Выводим итоговый результат
print(CENTER_SCENERY_LINE)
print(f"Отчет для пользователя: {user_name} ({user_age} г.)")
print(f"Твой Индекс Массы Тела: {user_bmi}")
print(f"Рекомендуемая норма воды: {water_l} л. в день")
print(FOOTR_SCENERY_LINE_UP)
print("     Расчет окончен. Будьте здоровы!")
print(FOOTR_SCENERY_LINE_DOWN)
