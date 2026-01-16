import random
import string

tudo = string.ascii_lowercase + string.ascii_uppercase + string.digits + string.punctuation

senha = []

while True:
    try:
        tamanho = int(input('Digite quantos caracteres deseja que a senha tenha: '))

        if tamanho <= 0:
            print('\033[31m [!] Por favor, digite um número maior que zero. \033[0m')
            continue

        elif tamanho < 6:
            print('\033[31m [!] Por favor, digite um número maior ou igual a 6 para maior segurança. \033[0m')
            continue

        else:
            break

    except ValueError:
        print('\033[31m [!] Por favor, digite um número válido. \033[0m')
        continue

for i in range(tamanho):
    senha.append(random.choice(tudo))

print('\033[32mSua nova senha é \033[0m', end='')
for letras in senha:
    print( letras, end='')






