import random

number_of_guesses = 0
max_guess = 0

print("Welcome to guess number game ")

while True:
    difficulty = input("Choose your difficulty (easy,medium,hard):")
    
    if difficulty.lower() == "easy":
        max_guess = 50
            
    elif difficulty.lower() == "medium":
        max_guess = 100
                
    elif difficulty.lower() == "hard":
        max_guess = 200
    else:
        print("Unknown difficulty, setting to easy")
        
    my_number = random.randint(1,max_guess)
    
    while True:
        guess = input(f"Guess a number between 1 - {max_guess}:")
        if guess.isdigit():
            guess = int(guess) 
            number_of_guesses += 1        
            if guess == my_number:             
                break   
            else: 
                if guess < my_number:
                    print("Your number is too small!")
                else:
                    print("Your number is too big!") 
        else:
                print("Guess only numbers!")                                                 
            
    print("Congtatulation, You have guessed number")
    print(f"You have used  {number_of_guesses}  guesses")
    number_of_guesses = 0
    user_want_to_quit = input("would you like to quit y/n:")
    if user_want_to_quit.lower() == "y":
        break
print("Thank you for playing")
