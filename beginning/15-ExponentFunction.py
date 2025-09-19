print(2**3)
print(pow(2,3))


def ex(num1, num2):
    result = 1
    for x in range(num2):
        result *= num1
    return result


print(ex(2,4))