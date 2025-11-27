def is_prime(z):
    if z % 2 == 0 or z % 3 == 0 or z % 5 == 0:
        print('Число простое') 
    else:
        print('Число составное')

def main():
     z = int(input('Введите число'))
     is_prime(z)      
     
if __name__ == '__main__':
    main()