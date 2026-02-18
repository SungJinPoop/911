import random
attemps_list = []
def show_score():
    if len(attemps_list) <= 0:
        print("There is currently no  high score, it's yours for the taking!")
    else:
        print("The current high score is {} attempts".format(min(attemps_list)))
def start_game():
    random_number = int(random.randint(1, 10))
    print("Hey There welcome to the game of guessing")
    player_name = input("Enter name")
    wanna_play = input("Hi {}, would you like to play the game? (Enter Yes/No)".format(player_name))
    attempts = 0
    show_score()    
    while wanna_play.lower() == "yes":
        try:
            guess = input("Pick a number between 1 and 10 ")
            if int(guess) < 1 or int(guess) > 10:
                raise ValueError("Please guess a number within the given range")
            if int(guess) == random_number:
                print("Congrats you have guessed the number correctly ")
                attempts += 1
                attemps_list.append(attempts)
                print("It took you {} attempts".format(attempts))
                play_again = input("Would you like to play again? (Enter Yes/No) ")
                attemps = 0
                show_score()
                random_number = int(random.randint(1, 10))
                if play_again.lower() == "no":
                    print("That's cool, have a nice day!")
                    break
                elif int(guess) > random_number:
                    print("It's lower")
                    attemps += 1
                elif int(guess) < random_number:
                    print("It's higher")
                    attemps += 1
        except ValueError as err:
            print("Oh no, that's not a valid value. Try again...")
            print("({})".format(err))         
        else:  
            print("That's cool, have a nice day!")
if __name__ == '__main__':
    start_game()