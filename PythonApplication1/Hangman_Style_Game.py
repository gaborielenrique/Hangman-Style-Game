# A simple hangman style game where the player can guess either the whole word or individual letters.

from time import sleep
import os

# Dictionary of words categorized by themes
words = {'house' : ["kitchen", "bathroom", "bedroom", "livingroom", "garage", "attic", "basement", "hallway", 
                    "balcony", "porch", "garden","patio", "chimney", "closet", "door", "window", "staircase", 
                    "roof", "fence", "driveway", "laundry", "pantry", "fireplace", "shed", "carport", "deck"], 
         'outdoors' : ['beach', 'camp', 'climb', 'hike', 'swim', 'tree', 'cloud', 'grill', 'run', 'skydive'], 
         "animals" : ["elephant", "giraffe", "penguin", "kangaroo", "alligator", "dolphin", "chimpanzee", 
                     "flamingo", "armadillo", "hedgehog", "ostrich", "sloth", "porcupine", "meerkat", 
                     "platypus", "manatee", "alpaca", "wombat"],
         "countries" : ["canada", "brazil", "australia", "germany", "thailand", "nigeria", "argentina", 
                        "japan", "sweden", "egypt", "portugal", "vietnam", "finland", "mexico", "turkey", 
                        "greece", "chile", "india"],
         "fruits" : ["apple", "banana", "cherry", "watermelon", "grapefruit", "pineapple", "strawberry", 
                     "mango", "blueberry", "raspberry", "cantaloupe", "blackberry", "pomegranate", "apricot", 
                     "plum", "lime", "fig", "pear"],
         "colors" : ["red", "blue", "green", "yellow", "purple", "orange", "pink", "turquoise", "magenta", 
                     "teal", "indigo", "violet", "scarlet", "gold", "silver", "maroon", "cyan", "beige"],
         "sports" : ["soccer", "basketball", "baseball", "tennis", "cricket", "hockey", "golf", "volleyball", 
                     "rugby", "badminton", "boxing", "wrestling", "swimming", "surfing", "cycling", "fencing", 
                     "archery", "karate"],
         "movies" : ["inception", "avatar", "gladiator", "titanic", "interstellar", "up", "frozen", "parasite",
                     "jaws", "psycho", "rocky", "alien", "coco","shrek", "joker", "goodfellas", "casablanca", 
                     "moana"],
         "foods" : ["pizza", "hamburger", "spaghetti", "taco", "sushi", "omelette", "sandwich", "pancake", 
                    "burrito", "salad", "lasagna", "curry", "noodles", "steak", "chowder", "paella", "quiche", 
                    "ramen"],
         "professions" : ["doctor", "teacher", "engineer", "pilot", "lawyer", "chef", "nurse", "artist", 
                          "writer", "scientist", "farmer", "architect", "mechanic", "musician", "actor", 
                          "photographer", "plumber", "electrician"]}

def get_random_word(dictionary : dict) -> tuple[str, str]:
    """
    Selects a random category and a random word from that category.
    Args:
        dictionary (dict): A dictionary where keys are categories and values are lists of words.
    Returns:
        tuple: A tuple containing the selected category and word.
    """

    import random

    category = random.choice(list(dictionary.keys()))
    word = random.choice(dictionary[category])

    return category, word

def display_word(word : str, guessed_letters : list) -> str:
    """
    Displays the word with guessed letters revealed and unguessed letters as underscores.
    Args:
        word (str): The word to be guessed.
        guessed_letters (list): A list of letters that have been guessed correctly.
    Returns:
        str: The word with guessed letters revealed and unguessed letters as underscores.
    """

    displayed_word = ' '.join([letter if letter in guessed_letters else '_' for letter in word])

    return displayed_word

# Initial prompt to start the game
answer = str(input("Do you want to play a game? (yes/no): ").strip().lower())
os.system('cls' if os.name == 'nt' else 'clear')

# Main game loop
while answer == "yes":

    # Game initialization
    done = False    # Flag to indicate if the game is over
    category, word = get_random_word(words)     # Get a random category and word
    letters_guessed_right = []      # List of correctly guessed letters
    letters_guessed_wrong = []      # List of incorrectly guessed letters
    attempts = 6    # Number of attempts the player has

    while not done and attempts > 0:

        display_word(word, letters_guessed_right)

        # Display game status
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f'Word: {display_word(word, letters_guessed_right)}')
        print(f'hint: {category}')
        print(f'Letters guessed right: {", ".join(letters_guessed_right)}')
        print(f'Letters guessed wrong: {", ".join(letters_guessed_wrong)}')
        print(f'Attempts left: {attempts}')
        sleep(1)

        guess = str(input('Do you want to guess a word or a letter? (word/letter): ').strip().lower())

        # Handle word guess
        if guess == 'word':

            os.system('cls' if os.name == 'nt' else 'clear')
            word_guess = str(input('Guess the word: ').strip().lower())

            # Check if the guessed word is correct
            if word_guess == word:

                os.system('cls' if os.name == 'nt' else 'clear')
                print(f'You guessed the word "{word}" from the category "{category}" correctly!')
                sleep(3)
                done = True

            else:

                os.system('cls' if os.name == 'nt' else 'clear')
                print(f'Wrong guess! The word was "{word}". Try again!')
                attempts = 0
                sleep(3)

                break
        
        # Handle letter guess
        elif guess == 'letter':

            os.system('cls' if os.name == 'nt' else 'clear')
            letter_guess = str(input('guess a letter: ').strip().lower())

            # Validate the letter guess
            if len(letter_guess) != 1 or not letter_guess.isalpha():

                print('Please enter a single letter.')
                sleep(2)

                continue

            # Check if the guessed letter is in the word
            if letter_guess in word:

                # Check if the letter was already guessed correctly
                if letter_guess in letters_guessed_right:

                    os.system('cls' if os.name == 'nt' else 'clear')
                    print(f'You already guessed the letter "{letter_guess}" right. Try again!')
                    sleep(2)

                    continue

                # Add the letter to the list of correctly guessed letters
                letters_guessed_right.append(letter_guess)

                os.system('cls' if os.name == 'nt' else 'clear')
                print(f'Good guess! The letter "{letter_guess}" is in the word.')
                sleep(2)

                # Check if all letters have been guessed
                if set(word) <= set(letters_guessed_right):

                    os.system('cls' if os.name == 'nt' else 'clear')
                    print(f'Congratulations! You guessed the word "{word}" from the category "{category}"!')
                    done = True
                    sleep(3)
            
            # Handle incorrect letter guess
            else:

                if letter_guess in letters_guessed_wrong:

                    os.system('cls' if os.name == 'nt' else 'clear')
                    print(f'You already guessed the letter "{letter_guess}" wrong. Try again!')

                    attempts -= 1
                    sleep(2)

                    continue

                letters_guessed_wrong.append(letter_guess)

                os.system('cls' if os.name == 'nt' else 'clear')
                print(f'Sorry, the letter "{letter_guess}" is not in the word.')
                attempts -= 1
                sleep(2)

    answer = str(input("Do you want to play again? (yes/no): ").strip().lower())

