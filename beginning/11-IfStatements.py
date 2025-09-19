is_male = True
is_tall = True

if is_male or is_tall:
    print("He is a male or tall or both")
else:
    print("She is neither male nor tall")


    

if is_male and is_tall:
    print("He is male and tall ")
elif is_male and not(is_tall):
    print("You are a short male!")
elif not(is_male) and is_tall:
    print("You are not male but are tall")
else:
    print("She is either not male or not tall or both")


def max_num(num1, num2, num3):
    if num1 >= num2 and num1 >= num3:
        return num1
    elif num2 >= num1 and num2 >= num3:
        return num2
    else:
        return num3
    
print(max_num(3, 4, 5))