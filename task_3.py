# Додавання множини голосних латинських літер до множини {c, d}
def add_vowels():
    A = {'c', 'd'}
    vowels = {'a', 'e', 'i', 'o', 'u', 'y'}
    print("Початкова множина:", A)
    print("Множина голосних:", vowels)

    A = A | vowels
    print("Результуюча множина:", A)
    return A


add_vowels()