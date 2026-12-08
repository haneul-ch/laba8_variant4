# main.py

def count_vowels(text: str) -> int:
    """
    Подсчитывает количество гласных букв (a, e, i, o, u) в строке.
    Функция нечувствительна к регистру.
    """
    if not isinstance(text, str):
        raise ValueError("Входные данные должны быть строкой")
        
    vowels = set("aeiou")
    # Приводим строку к нижнему регистру для нечувствительности к регистру
    return sum(1 for char in text.lower() if char in vowels)

# Для ручной проверки (если запустить файл напрямую)
if __name__ == "__main__":
    print(count_vowels("Hello World"))  # Ожидается: 3
    print(count_vowels("AEIOU"))        # Ожидается: 5