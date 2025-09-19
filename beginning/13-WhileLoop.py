i = 1

while i <= 10:
    print(f"{i}. Hello World")
    i = i + 1

secret_word = "giraffe"

guess = ""
count = 0
while guess != secret_word:
    guess = input("Enter guess: ")
    count += 1
    
print(f"You win at {count}th time")