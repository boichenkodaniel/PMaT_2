def count_vowels(text: str) -> int:
    vowels = {'а', 'е', 'ё', 'и', 'о', 'у', 'ы', 'э', 'ю', 'я', 'a', 'e', 'i', 'o', 'u', 'y'}
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count
def main():
    text = input("Введите текст: ").lower()
    print(f"Количество гласных букв в тексте: {count_vowels(text)}")
main()