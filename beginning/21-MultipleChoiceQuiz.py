from Question import Question

questions = [
    "What is the capital of France?\n(a) London\n(b) Berlin\n(c) Paris\n(d) Madrid",
    "Which planet is known as the Red Planet?\n(a) Earth\n(b) Mars\n(c) Jupiter\n(d) Venus",
    "Who wrote 'Romeo and Juliet'?\n(a) Charles Dickens\n(b) William Shakespeare\n(c) Mark Twain\n(d) Jane Austen",
    "What is the largest ocean on Earth?\n(a) Atlantic Ocean\n(b) Indian Ocean\n(c) Arctic Ocean\n(d) Pacific Ocean"
]

quest = [
    Question(questions[0], "c"),
    Question(questions[1], "b"),
    Question(questions[2], "b"),
    Question(questions[3], "d")
]

def run_test():
    choice = ""
    for q in quest:
        print(q.prompt)
        choice = input("What is your answer")
        if(choice == q.answer):
            print("Correct")
        else:
            print(f"No answer is {q.answer}")


run_test()
    

