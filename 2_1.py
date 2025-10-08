def sum_odd_numbers(n: int) -> int:
        total = 0
        for i in range(1, n + 1, 2):
            total += i
        return total

def main():
    try:
        n = int(input("Введите число N: "))
        if n < 1:
            print("Число должно быть положительным.")
            return
        print(f"Сумма нечетных чисел от 1 до {n} = {sum_odd_numbers(n)}")
    except ValueError:
        print("Ошибка: пожалуйста, введите целое число.")
main()