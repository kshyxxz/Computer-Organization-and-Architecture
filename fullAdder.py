a = int(input('Enter a binary digit : '))
b = int(input('Enter a binary digit : '))
c = int(input('Enter a carry : '))
sum = a ^ b ^ c
carry = (a&b)|((a^b)&c)
print(f'sum is {sum} and carry is {carry}')