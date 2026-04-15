import time
import random
import math


# --- 1. МАТЕМАТИЧЕСКИЙ БЛОК ---

def do_arithmetic():
    try:
        a = float(input("Первое число: "))
        op = input("Операция (+, -, *, /, **): ")
        b = float(input("Второе число: "))
        if op == "+":
            print(f"Результат: {a + b}")
        elif op == "-":
            print(f"Результат: {a - b}")
        elif op == "*":
            print(f"Результат: {a * b}")
        elif op == "/":
            if b == 0:
                print("Ошибка: деление на ноль!")
            else:
                print(f"Результат: {a / b}")
        elif op == "**":
            print(f"Результат: {a ** b}")
        else:
            print("Неизвестная операция")
    except ValueError:
        print("Ошибка: вводи только числа!")


def do_parity_check():
    try:
        n = int(float(input("Введи число: ")))
        print("Четное" if n % 2 == 0 else "Нечетное")
    except ValueError:
        print("Ошибка: введи целое число!")


def do_random():
    try:
        n1 = int(float(input("От: ")))
        n2 = int(float(input("До: ")))
        print(f"Случайное число: {random.randint(n1, n2)}")
    except ValueError:
        print("Ошибка: вводи числа!")


# --- 2. БЛОК ГЕОМЕТРИИ (ПЛОЩАДЬ И ОБЪЕМ) ---

def do_geometry():
    print("1. Площадь\n2. Объем")
    try:
        sub = int(input("Выбор: "))
        if sub == 1:
            print("1. Прямоугольник | 2. Квадрат | 3. Круг")
            fig = input("Выбор фигуры: ")
            if fig == "1":
                l, w = float(input("Длина: ")), float(input("Ширина: "))
                print(f"Площадь: {l * w}")
            elif fig == "2":
                s = float(input("Сторона: "))
                print(f"Площадь: {s ** 2}")
            elif fig == "3":
                r = float(input("Радиус: "))
                print(f"Площадь круга: {round(math.pi * (r ** 2), 2)}")
        elif sub == 2:
            print("1. Куб | 2. Параллелепипед | 3. Цилиндр")
            fig = input("Выбор фигуры: ")
            if fig == "1":
                a = float(input("Сторона: "))
                print(f"Объем: {a ** 3}")
            elif fig == "2":
                a, b, c = float(input("Длина: ")), float(input("Ширина: ")), float(input("Высота: "))
                print(f"Объем: {a * b * c}")
            elif fig == "3":
                r, h = float(input("Радиус: ")), float(input("Высота: "))
                print(f"Объем цилиндра: {round(math.pi * (r ** 2) * h, 2)}")
    except ValueError:
        print("Ошибка в геометрии!")


# --- 3. БЛОК ВРЕМЕНИ (ДНИ И СЕКУНДЫ) ---

def do_time_conversion():
    print("1. Конвертер дней (в годы/месяцы)\n2. Конвертер секунд (в дни/часы/мин)")
    sub = input("Выбор: ")
    try:
        if sub == "1":
            days = int(float(input("Сколько дней: ")))
            print(f"{days // 365} лет, {(days % 365) // 30} месяцев, {(days % 365) % 30} дней")
        elif sub == "2":
            sec = int(float(input("Сколько секунд: ")))
            d = sec // 86400
            ost = sec % 86400
            print(f"{d} дн, {ost // 3600} ч, {(ost % 3600) // 60} мин, {ost % 60} сек")
    except ValueError:
        print("Ошибка в расчете времени!")


# --- 4. БЫТОВОЙ БЛОК ---

def do_discounts():
    try:
        price = float(input("Старая цена: "))
        perc = float(input("Скидка %: "))
        save = price * (perc / 100)
        print(f"Экономия: {save}\nИтог: {price - save}")
    except ValueError:
        print("Ошибка в расчетах!")


# --- ГЛАВНОЕ МЕНЮ ---

while True:
    print("\n--- СУПЕР-КАЛЬКУЛЯТОР ---")
    print("1. Арифметика")
    print("2. Геометрия (Площадь/Объем)")
    print("3. Время (Дни/Секунды)")
    print("4. Проверка на четность")
    print("5. Рандомное число")
    print("6. Скидки")
    print("0. Выход")

    choice = input("\nВыбери раздел: ")

    if choice == "1":
        do_arithmetic()
    elif choice == "2":
        do_geometry()
    elif choice == "3":
        do_time_conversion()
    elif choice == "4":
        do_parity_check()
    elif choice == "5":
        do_random()
    elif choice == "6":
        do_discounts()
    elif choice == "0":
        print("Завершение работы... Пока!")
        break
    else:
        print("Пункт не найден")

    time.sleep(1.5)  # Небольшая пауза, чтобы успеть прочитать результат
