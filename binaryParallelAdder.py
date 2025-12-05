def fullAdder(a,b,c):

    sum = a ^ b ^ c
    carry = (a&b)|((a^b)&c)

    return sum,carry

def parallelAdder(aBin,bBin):

    cBit = 0
    result = ""

    for i in range(3,-1,-1):
        aBit = int(aBin[i])
        bBit = int(bBin[i])
        sumBit,carryBit = fullAdder(aBit,bBit,cBit)
        result = str(sumBit) + result
        cBit = carryBit

    if(carryBit):
        result = "1" + result

    return result

a = input('Enter first bin num  : ')
b = input('Enter second bin num : ')

sum = parallelAdder(a,b)

print(f'The result is {sum}')