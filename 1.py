n=int(input('Введите число: '))
a=0
while n!=0:
    if n%3==0:
        n=int((n-10)/2)
    elif n%2==0:
        n=int(n*3)
    elif n%5==0:
        n=int(n**0.5)
    elif n%7==0:
        n=int(n**(1/3))
    else:
        n-=1
    a+=1
    if a==1_000_000:
        print('Бесконечный цикл')
        break
if a<1_000_000:         
    print('Количество операций: ',a)