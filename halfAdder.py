a = int(input('Enter a binary digit : '))
b = int(input('Enter a binary digit : '))
sum = a ^ b
carry = a & b
print(f'The sum is {sum} and carry is {carry}')