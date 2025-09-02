import random

word_bank = ['alpha', 'barbie', 'pink', 'brainrot', 'love']
word = random.choice(word_bank) #random.choice() method randomly selects word from the list

guessedWord = ['_'] * len(word) #len() function returns the num characters in a string
attempts = 10

while attempts > 0:
    print('\nCurrent word: ' + ' '.join(guessedWord)) #joins the stirngs in guessedWord
    guess = input('Guess a letter: ').lower() #turns letter lowercase
    if guess in word: #checks if letter is in word
        for i in range(len(word)): #iterates through entire word
            if word[i] == guess: #checks each letter of word w/ guess letter, if match then
                guessedWord[i] = guess #changes the list to hold the guessed letter at that index
        print('Great guess!')
    else:
        attempts -= 1
        print('Wrong guess! Attempts left: ' + str(attempts))
    if '_' not in guessedWord:
        print('\nCongratulations!! You guessed the word: ' + word)
        break #exits the loop
    elif attempts == 0:
        print('\nYou\'ve run out of attempts! The word was: ' + word)



        

