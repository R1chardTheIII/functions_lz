def sum_digits(numb):
  
  sum = 0

  while numb > 0:
    digit = numb % 10
    sum = sum + digit
    numb = numb // 10
  return sum
def  main():
    numb = int(input('Введите число'))
    sum = 0
    sum = sum_digits(numb)
    print('Сумма цифр в числе равна - ', sum)
    
if __name__ == '__main__':
     main()