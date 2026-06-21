print(" please answer all the questions indivigually !!!!! -  for example between each answer press enter " )

incorrect_answers = 0
correct_answers = 0
while True:
    # Question 1 
    dogNames = []   

    for i in range(3):
        name = input((" Q1 : Enter the name of all my dogs: ")).upper()
        dogNames.append(name)

    correctAnswers = ["LOLA", "LILLY", "NALA"]

    if sorted(dogNames) == sorted(correctAnswers):
        print("Correct!")
        correct_answers = correct_answers + 1        
    else:
        print("Incorrect.")
        incorrect_answers = incorrect_answers + 1 
    #Question 2

    SportsPlayed = []

    for i in range(2):
        sport = input (" Q2 : what are the 2 sports i used to do / play? : " ).upper()
        SportsPlayed.append(sport)

        correctAnswers = ["RUGBY", "SWIMMING"]

    if sorted(SportsPlayed) == sorted(correctAnswers):
        print("Correct!")
        correct_answers = correct_answers + 1        
    else:
        print("Incorrect.")
        incorrect_answers = incorrect_answers + 1

    #Question 3

    answer = ("DAVID LOYDS")
    gymans = input(" Q3 : what is the name of your gym? : ").upper()
    if gymans == answer:
        print("Correct!")
        correct_answers = correct_answers + 1        
    else:
        print("Incorrect.")
        incorrect_answers = incorrect_answers + 1

    #Question 4

    answer = ("XBOX")

    consans = input("Q4 : What is your fav games console? : ").upper()

    if consans == answer:
        print("Correct!")
        correct_answers = correct_answers + 1        
    else:
        print("Incorrect.")
        incorrect_answers = incorrect_answers + 1

    # final question / 5

    answer = ("RYZEN")

    cpuans = input(" Q5 : what brand cpu do i have - AMD / INTEL? : ").upper()

    if cpuans == answer:
        print("Correct!")
        correct_answers = correct_answers + 1        
    else:
        print("Incorrect.")
        incorrect_answers = incorrect_answers + 1

    break

print("""
END OF QUIZ!!!
your total correct answers are: """ + str(correct_answers) + """
your total incorrect answers are: """ + str(incorrect_answers)+ """
:) """)
    
    
