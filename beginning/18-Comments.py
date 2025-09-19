try:
    number = int(input("Enter a number: "))
    print(number)
except ZeroDivisionError as zw:
    print(zw)
except ValueError as ve:
    print(ve)




