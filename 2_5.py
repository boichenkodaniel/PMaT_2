from module import sum_odd_numbers,gcd,count_vowels,gcd_extended

def main():
    try:
        n = int(input("Введите число N для расчета суммы нечетных чисел от 1 до N: "))
        if n < 1:
            print("Число должно быть положительным.")
        print(f"Сумма нечетных чисел от 1 до {n} = {sum_odd_numbers(n)}")

        print("Вычисление НОД")
        num1 = int(input("Введите первое число: "))
        num2 = int(input("Введите второе число: "))
        print(f"НОД чисел {num1} и {num2}: {gcd(num1, num2)}")

        text = input("Введите текст для подсчета гласных букв: ").lower()
        print(f"Количество гласных букв в тексте: {count_vowels(text)}")

        print("Вычисление НОД по расширенному алгоритму Евклида")
        a = int(input("Введите первое число: "))
        b = int(input("Введите второе число: "))
        gcd_val, s, t = gcd_extended(a, b)
        print(f"Расширенный алгоритм: {a}×({s}) + {b}×({t}) = {gcd_val}")
        print(f"Проверка: {a}×{s} + {b}×{t} = {a * s + b * t}")
    except ValueError:
        print("Ошибка: пожалуйста, введите целые числа.")
main()