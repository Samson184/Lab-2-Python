# Пошук першого слова, що розпочинається з літери «к»
def find_word_k(words):
    for word in words:
        if word.lower().startswith("к"):
            return word
    return None


# Введення та перевірка речення (щонайменше 7 слів)
while True:
    sentence = input("Введіть речення (щонайменше 7 слів): ").strip()
    words = sentence.split()
    if len(words) >= 7:
        break
    print(f"Помилка: введено слів — {len(words)}, потрібно щонайменше 7.")

# Виведення результату
result = find_word_k(words)
if result:
    print(f"Знайдене слово на літеру «к»: {result}")
else:
    print("У реченні немає слів, що розпочинаються на літеру «к».")