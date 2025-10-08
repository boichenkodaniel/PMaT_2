def gcd_extended(a, b):
    if a == 0:
        return abs(b), 0, 1 if b >= 0 else -1
    a, b = abs(a), abs(b)
    s0, s1, t0, t1 =1, 0, 0, 1
    while b != 0:
        q = a // b
        a, b = b, a % b
        s0, s1 =  s1, s0 - q * s1
        t0, t1 = t1, t0 - q * t1
    return a, s0, t0
def main():
    try:
        a = int(input("Введите первое число: "))
        b = int(input("Введите второе число: "))
        gcd_val, s, t = gcd_extended(a, b)
        print(f"Расширенный алгоритм: {a}×({s}) + {b}×({t}) = {gcd_val}")
        print(f"Проверка: {a}×{s} + {b}×{t} = {a * s + b * t}")
    except ValueError:
        print("Ошибка: пожалуйста, введите целые числа.")
main()