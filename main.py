import random

# Generate a random number between 1 and 100
random_number = random.randint(1, 100)

# Function to prompt the user to guess the number
def generate_random_number():
    guess = False
    
    while guess == False:
        # Prompt the user to enter their guess and handle invalid input
        try:
            user_input = int(input("Guess a number between 1 and 100: "))
        except ValueError:
            print("\nInvalid input. Please enter a valid number.")
            continue
        # Check if the user's input is within the valid range
        if user_input < 1 or user_input > 100:
            print("Invalid input. Please enter a number between 1 and 100.")
            continue  
        # print(f"The random number is: {random_number}\n") # Print the random number for testing purposes
        # Check if the user's guess is correct
        if user_input == random_number:
            print("Congratulations! You guessed the number.")
            guess = True
        # Check if the user's guess is too low or too high            
        elif user_input < random_number:
            print("Too low. Try again.")
        else:
            print("Too high. Try again.")
        
generate_random_number()
