import re
from collections import Counter

# НАСТРОЙКИ
LANGUAGE = "ru"  # ru или en

# Длина кода одного символа.
# Например, 3 означает 000, 001, 002...
# Если коды уже разделены пробелами, поставь None.
BLOCK_SIZE = 3

FREQUENCIES = {
    "ru": "оеаинтсрвлкмдпуяызьгбчйхжшюцщэфъ",
    "en": "etaoinshrdlcumwfgypbvkjxqz"
}

def tokenize(text, block_size):
    result = []

    for part in re.findall(r'[0-3]+|[^0-3]+', text):
        if re.fullmatch(r'[0-3]+', part):
            if block_size:
                if len(part) % block_size != 0:
                    raise ValueError(
                        f"Неверная длина последовательности: {part}"
                    )
                result.extend(
                    part[i:i+block_size]
                    for i in range(0, len(part), block_size)
                )
            else:
                result.extend(part.split())
        else:
            result.append(part)

    return result


def analyze(text):
    tokens = tokenize(text, BLOCK_SIZE)

    codes = [x for x in tokens if re.fullmatch(r'[0-3]+', x)]

    counts = Counter(codes)
    total = len(codes)

    print("\n=== ЧАСТОТНЫЙ АНАЛИЗ ===")
    print(f"Всего символов: {total}\n")

    language_letters = FREQUENCIES[LANGUAGE]

    for i, (code, count) in enumerate(counts.most_common()):
        percent = count / total * 100
        letter = (
            language_letters[i]
            if i < len(language_letters)
            else "?"
        )

        print(
            f"{code:>8} | {count:>5} | "
            f"{percent:6.2f}% | предположение: {letter}"
        )

    print("\n=== ТАБЛИЦА ДЛЯ РУЧНОГО ДЕКОДИРОВАНИЯ ===")

    mapping = {}

    for i, (code, _) in enumerate(counts.most_common()):
        if i < len(language_letters):
            mapping[code] = language_letters[i]

    print(mapping)

    print("\n=== ЧЕРНОВОЙ ТЕКСТ ===")

    output = ""

    for token in tokens:
        if token in mapping:
            output += mapping[token]
        else:
            output += token

    print(output)


if __name__ == "__main__":
    print("Вставь шифротекст:")
    text = input("> ")

    analyze(text)

