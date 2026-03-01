import random

class FruitQuiz:

    def __init__(self):

        self.fruits={'apple':'red',
                     'orange':'orange',
                     'banana':'yellow',
                     'watermelon':'green',
                     'apple':'red',
                     'kiwi':'brown',
                     'grapes':'green'}
        
    def quiz(self):
        while(True):

            fruit,color=random.choice(list(self.fruits.items()))
            print("What is the color of",fruit)

            user_answer=input()

            if(user_answer.lower()== color):
                print("Correect answer")
            else:
                print("Wrong answer")

            option=int(input("enter 0,if you want to play again otherwise enter 1 :"))
            if (option):
                break
print("welcome to fruit quiz")
fq=FruitQuiz()
fq.quiz()