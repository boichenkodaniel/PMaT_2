def sum_odd_numbers(n: int) -> int:
    total = 0
    for i in range(1, n + 1, 2):
        total += i
    return total

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def count_vowels(text: str) -> int:
    vowels = {'а', 'е', 'ё', 'и', 'о', 'у', 'ы', 'э', 'ю', 'я', 'a', 'e', 'i', 'o', 'u', 'y'}
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count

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