def print_translation(text):
    print(f"Соответствующее слово: {text}")


numbers_dict = {1: 'One', 2: 'Two', 3: 'Three', 4: 'Four', 5: 'Five', }

try:
    number = int(input("Введите число от 1 до 5: "))
    if number in numbers_dict:
        print(f'Соответствующее слово: {numbers_dict[number]}')
    else:
        print("Число находится за интервалом от 1 до 5")

except ValueError:
    print("Вы ввели некорректное число!")