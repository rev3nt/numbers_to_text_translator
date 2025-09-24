def print_translation(text):
    print(f"Соответствующее слово: {text}")


try:
    number = int(input("Введите число от 1 до 5: "))
except ValueError:
    print("Вы ввели некорректное число!")
else:
    if number == 1:
        print_translation("One")
    elif number == 2:
        print_translation("Two")
    elif number == 3:
        print_translation("Three")
    elif number == 4:
        print_translation("Four")
    elif number == 5:
        print_translation("Five")
    else:
        print("Число находится за интервалом от 1 до 5")
