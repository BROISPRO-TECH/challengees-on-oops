class flashcard:

    def __init__(self,word,meaning):
        self.word=word
        self.meaning=meaning

    def __str__(self):

        return self.word+'('+self.meaning+')'
flash = []
print("Welcomed to flashcard application😊😊😊👍")
while(True):
    word=input("Enter the name you want to add to flashcard")
    meaning=input("Enter the meaning of your name")

    flash.append(flashcard(word,meaning))
    option=int(input("Enter 0 if u want to play again or press 1 to exit the game"))
    if(option):
        break
print("\nYour flashcards")
for i in flash:
    print(">",i)