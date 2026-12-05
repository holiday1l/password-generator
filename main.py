
import string
import random


def generator_password(len_password, count_password):

    characters = ''


    lower_letter = get_yes_no_answer('Использовать строчные буквы? (Да/Нет) - ')
    upper_letter = get_yes_no_answer('Использовать заглавные буквы? (Да/Нет) - ')
    number_letter = get_yes_no_answer('Использовать цифры? (Да/Нет) - ')
    symbols_letter = get_yes_no_answer('Использовать специальные символы? (Да/Нет) - ')

    if lower_letter.lower() == 'да':
        characters += string.ascii_lowercase
    if upper_letter.lower() == 'да':
        characters += string.ascii_uppercase
    if number_letter.lower() == 'да':
        characters += string.digits
    if symbols_letter.lower() == 'да':
        characters += string.punctuation

  
    if not characters:
        return 'Вы не выбрали ни одного типа символов!'


    list_password = ''

    for l in range(count_password):
        password = ''

        for i in range(len_password):
            password += random.choice(characters)

        list_password += str(l + 1) + '. ' + password + '\n'

    return list_password

def get_yes_no_answer(question):
    answer = input(question)
    while answer.lower() not in ('да','нет'):
        print('Введите Да/Нет')
        answer = input(question)

    return answer
        



correct = False

while not correct:
    try:
        len_password = int(input('Введите длину пароля - '))
        count_password = int(input('Сколько хотите сгенерировать паролей? - '))

    except ValueError:
        print('Нужно ввести число!')

    else:
        if len_password < 4:
            print('Минимальная длина пароля - 4 символа')
        elif len_password > 64:
            print('Максимальная длина пароль - 64 символа')
        elif count_password <= 0:
            print('Количество паролей должно быть больше нуля')
        else:
            correct = True
        



        


password = generator_password(len_password, count_password)

print(30 * '=')
print('    ГЕНЕРАТОР ПАРОЛЕЙ')
print(30 * '=')
print(f'Сгенерировано паролей: {count_password}\nДлина каждого пароля: {len_password}\n{password}')
