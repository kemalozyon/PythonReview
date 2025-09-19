def translate(phrase):
    newWord = str()
    for chars in phrase:
        if (
            chars.lower() in "aeiou"
        ):  # chars == "a" or chars == "e" or chars == "i" or chars == "o" or chars == "u":
            if chars.isupper():
                newWord += "G"
            else:
                newWord += "g"
        else:
            newWord += chars
    return newWord


print(translate(input("Enter a string: ")))
