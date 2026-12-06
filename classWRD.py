import random
import tkinter as tk

window = tk.Tk()
window.title('Wordle')
window.geometry('300x300')

guessnum = 0

def getWord(): 
    #global guessnum
    global guessnum 
    guessedWord = EntryBox.get()

    #print('Guess is', guessedWord)
    if guessedWord in wordlist:
        for kk in range(5):
            label = tk.Label(text = guessedWord[kk].upper(), font = 15, borderwidth = 1, pady = 5, relief = 'solid')
            label.grid(row = guessnum, column = kk, sticky = tk.NSEW)
            if guessedWord[kk] in chosenWord:
                if guessedWord[kk] == chosenWord[kk]:
                    label.config(bg = 'green')
                    label.config(fg = 'white')
                else: 
                    label.config(bg = 'gold')
                    label.config(fg = 'white')

            else: 
                label.config(bg = 'grey')
                label.config(fg = 'white')


    else: 
        print('Invalid word, please enter again')
    
    guessnum = guessnum + 1

EntryBox = tk.Entry()
EntryBox.grid(row = 99, column = 0, columnspan = 5)
GuessButton = tk.Button(text = 'Guess', command = getWord)
GuessButton.grid(row = 100, column = 0, columnspan = 5)



with open('Five_letterwords_new.txt') as file: 
    words = file.read()

wordlist = words.split('\n')
chosenWord = random.choice(wordlist)
print(chosenWord)





tk.mainloop()
