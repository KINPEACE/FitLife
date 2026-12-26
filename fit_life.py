# Программа Fitlife
# Шаг 1: Задаем переменные
title_scenery_line_up = "=" * 40 + "\n"
title_scenery_line_down = "\n" + "=" * 40
water_per_ml = 30
water_per_l = 1000
center_scenery_line = "=" * 40 + "\n"
footr_scenery_line_up = "\n" + "=" * 40 + "\n"
footr_scenery_line_down = "\n" + "=" * 40

# Шаг 2: Выводим приветствие
print(title_scenery_line_up)
print("         Приветствую в Fitlife")
print(title_scenery_line_down)

# Шаг 3: Спрашиваем имя
user_name = input("Как вас зовут? ")

# Шаг 4: Спрашиваем возраст
while True:
    try:
        user_age = int(input("Сколько вам лет? "))
        if user_age != int:
            break
    except ValueError:
        print("---Это не число. Попробуйте снова.---")

# Шаг 5: Спрашиваем вес
while True:
    try:
        user_wieght = float(input("Какой у вас вес? "))
        if user_wieght != float:
            break
    except ValueError:
        print("---Пишите цифрами, исп. точку 55.5, а не запятую: 55,5---")

# Шаг 6: Спрашиваем рост
while True:
    try:
        user_hight = float(input("Какой у вас рост? "))
        if user_hight != float:
            break
    except ValueError:
        print("---Пишите цифрами, исп. точку 1.8, а не запятую: 1,8---")


# Шаг 7: Вычисляем ИМТ
user_bmi = round(user_wieght / (user_hight ** 2), 1)

# Шаг 8: Вычесляем рекомендуемую норму воды
water_ml = user_wieght * water_per_ml
water_l = round(water_ml / water_per_l, 1)

# Шаг 9: Выводим итоговый результат
print(center_scenery_line)
print(f"Отчет для пользователя: {user_name} ({user_age} г.)")
print(f"Твой Индекс Массы Тела: {user_bmi}")
print(f"Рекомендуемая норма воды: {water_l} л. в день")
print(footr_scenery_line_up)
print("     Расчет окончен. Будьте здоровы!")
print(footr_scenery_line_down)
