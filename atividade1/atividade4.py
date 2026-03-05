num = [1,7,13,8,5,6,9]
num[2] =3
print(num)
num.sort(reverse=True)
num.pop(5)
num.insert(2,10)
print(f'esses sao{num}')
if 5 in num:
    num.remove(5)
else:
    print('nao achei numero 5')