def dlina(r):
    z = 2 * 3.14 * int(r)   
    return z

def square(r):
    S = 3.14 * int(r)**2   
    return S

def main():
    radius = input('Введите радиус круга в сантиметрах')
    print('Длина окружности в сантиметрах равна',dlina(radius),)    
    print('Площадь круга в сантиметрах квадратных равна',square(radius))      
if __name__ == '__main__':
    main()