def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def main():
    try:
        num1 = int(input("Введите первое число: "))
        num2 = int(input("Введите второе число: "))
        print(f"НОД чисел {num1} и {num2}: {gcd(num1, num2)}")

    except ValueError:
        print("Ошибка: пожалуйста, введите целые числа.")
main()