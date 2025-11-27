def is_even(numb):
    if numb % 2 == 0:
        print('Чётное число')
    else: 
        print('Не чётное число')

def main():
    numb = int(input('Введите число'))
    is_even(numb)

if __name__ == '__main__':
    main()


