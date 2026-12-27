# Розбиття списку на два списки за номером елемента
def split_list():
    A = list(map(int, input("Введіть елементи списку через пробіл: ").split()))
    while len(A) == 0:
        A = list(map(int, input("Список порожній, введіть ще раз: ").split()))
    print("Початковий список:", A)

    # Введення та перевірка номера елемента
    k = int(input("Введіть номер елемента для розбиття: "))
    while k < 0 or k >= len(A):
        k = int(input("Введіть номер ще раз: "))

    # Розподіл елементів між двома списками
    list1 = []
    list2 = []
    for x in range(len(A)):
        if x < k:
            list1.append(A[x])
        else:
            list2.append(A[x])

    print("Перший список:", list1)
    print("Другий список:", list2)
    return list1, list2


split_list()