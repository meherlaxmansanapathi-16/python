import random
import hangman
word_list=["apple","banana","mango"]
print("Lets play Hangman!")
print("You have only 6 lives so try to guess the word within 6 lives! Good luck!")
chosen_word=random.choice(word_list)
list_name=list(chosen_word)
n=len(list_name)
new_list=['_']*n
print(new_list)
count=0
while True:
    letter=(input("Guess the letter:"))
    if letter in list_name:
        for i in range(n):
            if list_name[i]==letter:
                new_list[i]=letter
        print(new_list)
        print(hangman.hangman[count])
        if list_name==new_list:
            print("You win")
            break
        

    if letter not in list_name:
        print(f"You guessed {letter} that is not present in the word.So you lose a life")
        print(new_list)
        count=count+1
        print(hangman.hangman[count])
        if count==6:
            print(f"YOu lose! The correct word is {list_name}")
            break
        
        

