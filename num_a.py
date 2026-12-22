# Проверка, является ли число простым
def is_prime(n):
    if n < 2: return False        # 0, 1 и отрицательные — не простые
    if n == 2: return True        # 2 — простое
    if n % 2 == 0: return False   # остальные чётные — не простые
    i = 3
    while i * i <= n:             # проверяем делители до корня из числа
        if n % i == 0: return False
        i += 2                    # только нечётные делители
    return True

# Проверка, является ли число полным квадратом
def is_square(n):
    if n < 0: return False        # отрицательные не квадраты
    root = int(n ** 0.5)          # корень из числа
    return root * root == n       # если корень целый — квадрат

def main():
    while True:
        s = input("Введите число: ").strip()
        try:
            n = int(s)            # пытаемся превратить ввод в целое число
        except ValueError:        # если ввели не число
            print("Ошибка: введено не целое число")
            continue              # просим ввести число заново

        print("Ваше число:", n)

        # Знак числа
        if n > 0:
            print("Положительное: да")
        elif n < 0:
            print("Положительное: нет (отрицательное)")
        else:
            print("Положительное: нет (ноль)")

        # Остальные характеристики
        print("Четное:", "да" if n % 2 == 0 else "нет")
        print("Делится на 3:", "да" if n % 3 == 0 else "нет")
        print("Делится на 5:", "да" if n % 5 == 0 else "нет")
        print("Простое:", "да" if is_prime(n) else "нет")
        print("Количество цифр:", len(str(abs(n))))
        print("Полный квадрат:", "да" if is_square(n) else "нет")

        # Спрашиваем, продолжать ли
        answer = input("Проверить ещё одно число? (да/нет): ").strip().lower()
        if answer != "да":
            break

main()