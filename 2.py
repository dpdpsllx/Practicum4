print("Какие два слова передал первой радиограммой Александр Попов?")
answer1 = input("Первое слово: ")
answer2 = input("Второе слово: ")
if (answer1 == 'примите' or answer1 == 'Примите') and (answer2 == 'программу' or answer2 == 'Программу'):
    print('Верно')
else:
    print('Неверно')
