from time import sleep
from random import randint

# Return: int
# Purpose: Generates a random number, displays the dice face, and returns the number
def diceDisplay():
    val = randint(1, 6)
    if val == 1:
        print(" ___________")
        print("|           |")
        print("|    ---    |")
        print("|   |   |   |")
        print("|    ---    |")
        print("|___________|")

    elif val == 2:
        print(" ___________")
        print("|         _ |")
        print("|        |_| |")
        print("| _         |")
        print("| |_|       |")
        print("|___________|")

    elif val == 3:
        print(" ___________")
        print("|         _ |")
        print("|    _ |_| |")
        print("| _ |_|     |")
        print("| |_|       |")
        print("|___________|")

    elif val == 4:
        print(" ___________")
        print("|  _    _  |")
        print("| |_|  |_| |")
        print("|  _    _  |")
        print("| |_|  |_| |")
        print("|___________|")

    elif val == 5:
        print(" ___________")
        print("|  _    _  |")
        print("| |_| _ |_| |")
        print("|  _ |_| _  |")
        print("| |_|  |_| |")
        print("|___________|")

    elif val == 6:
        print(" ___________")
        print("|  _    _  |")
        print("| |_|  |_| |")
        print("|  _    _  |")
        print("| |_|  |_| |")
        print("|  _    _  |")
        print("| |_|  |_| |")
        print("|___________|")

    return val

# Return: 1 int for choice
# Parameters: none
# Purpose: To get the mini-game menu selection
def GameMenu():
    # Declare and initialize variables
    choice = 0
    
    while choice < 1 or choice > 3:
        try:
            # Display menu
            print("==============================")
            print("1. See Rules")
            print("2. Play Round")
            print("3. Exit to Main Menu")
            print("______________________________")
            # Prompt for choice
            choice = int(input("Please choose from the menu: ")) 
            if choice < 1 or choice > 3:
                print("Please enter only 1, 2, or 3\n")
        except ValueError:
            print("\nMust type a number\n")
            
    # Return choice
    return choice

# Return: int
# Parameters: none
# Purpose: Game that asks the user to guess a dice roll total
def GuessTheRoll():
    # Create constant to store 5 rounds
    ROUNDS = 5
    # Declare and initialize variables
    menuSelection = diceTotal = playerGuess = diceOne = diceTwo = score = compScore = 0
    
    # Display Title
    print("\n\nWelcome to my guess the dice sum game\n\n")
    sleep(1)
    print("        GUESS\n")
    sleep(1)
    print("          THE\n")
    sleep(1)
    print("          SUM\n")
    sleep(1)

    # Loop until user chooses to return to main menu
    while menuSelection != 3:
        # Display menu and prompt for choice
        menuSelection = GameMenu()

        # If user picked 1 display rules
        if menuSelection == 1:
            print(f"\n{'*'*40}")
            print("\nThe player tries to guess what the sum of the 2 dice thrown will be")
            print("If the player guesses right they earn a point. If not the computer gets a point")
            print("Highest score after 5 rounds wins\n")
            print(f"{'*'*40}\n")
            
        # If user picked 2 play game
        elif menuSelection == 2:
            # Re-set score
            score = compScore = 0
            
            # Loop game 5 times
            for i in range(ROUNDS):
                # Reset playerGuess to ensure loop runs
                playerGuess = 0
                
                # Display round #
                print(f"\n{'*'*40}")
                print(f"\nROUND {i+1}".center(40)+"\n")
                print(f"\n{'*'*40}")

                # Prompt user for guess of sum of 2 dice
                while playerGuess < 2 or playerGuess > 12:
                    try:
                        playerGuess = int(input("\nPlease guess a sum of the 2 dice (2-12): "))
                        if playerGuess < 2 or playerGuess > 12:
                            print("\nYour guess must be between 2 and 12. Please try again")
                    except ValueError:
                        print("\nMust type a number\n")

                # Roll/display Dice
                sleep(1)
                print("\nHere comes the first roll....")
                sleep(.5)
                diceOne = diceDisplay()
                
                print("\nHere comes the second roll....")
                sleep(.5)
                diceTwo = diceDisplay()

                # Sum dice
                diceTotal = diceOne + diceTwo
                print(f"\nThe roll totaled {diceTotal}")

                # If user is correct give 1 point
                if playerGuess == diceTotal:
                    print(f"\n\nYour guess was {playerGuess} - You were right!")
                    score += 1
                # If user in wrong computer gets a point
                else:
                    print(f"\n\nSorry, your guess of {playerGuess} is not correct")
                    compScore += 1

                print(f"\nCurrent score: \nPlayer: {score} \nComputer: {compScore}\n\n")

            final_points = 0
            if score > compScore:
                print(f"All {ROUNDS} rounds are finished. The winner is Player! (You earned {score} points)")
                final_points = 5
            elif compScore > score: 
                print(f"All {ROUNDS} rounds are finished. The winner is Computer! (You earned {score} points)") 
                final_points = -5
            else: 
                print(f"All {ROUNDS} rounds are finished. It's a tie! (You earned {score} points)")

            return final_points
            
        # If user picked 3 exit back to main menu
        elif menuSelection == 3:
            print("\nThanks for playing the Guess The Sum game!\n")

    return 0

# Return: int
# Parameters: 1 string for name
# Purpose: This game lets the player draw a card and the computer - high card wins
def HighCardWins(name):
    # Create cards
    # Standardized card strings to avoid display issues due to leading whitespace
    ACE = """*- - -*
| ♣   |
|  A  |
|   ♣ |
*- - -*"""
    KING = """*- - -*
| ♣   |
|  K  |
|   ♣ |
*- - -*"""
    QUEEN = """*- - -*
| ♣   |
|  Q  |
|   ♣ |
*- - -*"""
    JACK = """*- - -*
| ♣   |
|  J  |
|   ♣ |
*- - -*"""
    TEN = """*- - -*
| ♣   |
|  10 |
|   ♣ |
*- - -*"""
    NINE = """*- - -*
| ♣   |
|  9  |
|   ♣ |
*- - -*"""
    EIGHT = """*- - -*
| ♣   |
|  8  |
|   ♣ |
*- - -*"""
    SEVEN = """*- - -*
| ♣   |
|  7  |
|   ♣ |
*- - -*"""
    SIX = """*- - -*
| ♣   |
|  6  |
|   ♣ |
*- - -*"""
    FIVE = """*- - -*
| ♣   |
|  5  |
|   ♣ |
*- - -*"""
    FOUR = """*- - -*
| ♣   |
|  4  |
|   ♣ |
*- - -*"""
    THREE = """*- - -*
| ♣   |
|  3  |
|   ♣ |
*- - -*"""
    TWO = """*- - -*
| ♣   |
|  2  |
|   ♣ |
*- - -*"""
    # Create a list to store the cards (string representation)
    # The order MUST be 2, 3, 4, ..., K, A to match the index math used later (cardValue - 2)
    cardList = [TWO, THREE, FOUR, FIVE, SIX, SEVEN, EIGHT, NINE, TEN, JACK, QUEEN, KING, ACE]
    
    # Declare and initialize variables
    playerCard = menuSelection = compCard = playerScore = compScore = 0
    turn = 1

    # Display Title
    print("\n\n  Welcome to High Card Wins\n\n")
    print("        HIGH\n")
    sleep(1)
    print("        CARD\n")
    sleep(1)
    print("        WINS\n")
    sleep(1)
    
    while menuSelection != 3:
        # Display menu
        menuSelection = GameMenu()
        
        # If user picked 1 display rules
        if menuSelection == 1:
            print(f"\n{'*'*40}")
            print("\nThe player draws a card\nThe computer draws a card\nHighest card wins (Ace is High, 2 is Low). First to 5 points wins the game and awards 5 points to the arcade score.")
            print(f"{'*'*40}\n")
            
        # If user picked 2 play game
        elif menuSelection == 2:
            playerScore = compScore = 0
            turn = 1
            # Loop game until someone gets 5 points
            while playerScore != 5 and compScore != 5:
                print(f" Round {turn} ".center(40,'*'))
                input(f"\nOkay {name}, Press enter to draw a card:")
                sleep(.5)
                
                # Generate a random card for player (value 2 through 14)
                playerCard = randint(2, 14)
                # Generate a random card for computer
                compCard = randint(2, 14)
                
                # Display player card
                # The index for the string list is (cardValue - 2)
                print(f"\nPlayer card is \n{cardList[playerCard-2]}")
                
                print("\nNow it's the computers turn..")
                sleep(.5)
                
                # Display computer card
                print(f"\nComputer card is \n{cardList[compCard-2]}")
                sleep(.5)
                
                # If player card is higher player gets 1 point
                if playerCard > compCard:
                    playerScore += 1
                    print(f"The winner of round {turn} is {name}\n")
                # If computer card is higher computer gets 1 point
                elif compCard > playerCard:
                    compScore += 1
                    print(f"The winner of round {turn} is The Computer\n")
                else:
                    print(f"\nRound {turn} is a tie... No points for anyone\n")
                    
                print(f"Running score after round {turn}: \nPlayer: {playerScore} \nComputer: {compScore}\n")
                turn += 1
                
            # Display winner of game and set final score
            sleep(1)
            final_score = 0 
            if playerScore == 5:
                print(f"Game over! The winner is {name}! (+5 points)\n") 
                final_score = 5 
            elif compScore == 5:
                print(f"Game over! The computer wins! (+0 points)\n")     
                final_score = -5

            return final_score
        
        # If user picked 3 exit back to main menu
        elif menuSelection == 3:
            print("\nThanks for playing!\n")
            return 0
        else:
            return 0 # Should not be reached if GameMenu() is correct

# Return: int
# Parameters: 1 string for name
# Purpose: This game will ask questions and award points or take them away
def TriviaGame(playerName):
    # List of questions [Question, [A, B, C, D], CorrectLetter]
    Animals = [
        ["What animal runs the fastest",["Cheetah","Gazelle","Pronghorn","Zebra"],"A"],
        ["What is a baby goat called",["Kid","Lamb","Calf","Chick"],"A"],
        ["Which bird is known for its incredible memory and ability to mimic human speech",["Parrot","Crow","Starling","Hummingbird"],"B"],
        ["How many legs does a spider have",["4","6","8","10"],"C"],
        ["What large mammal lives in both North America and Europe",["Grizzly Bear","Brown Bear","Moose","Reindeer"],"B"]
        ]
    Cars = [
        ["Which company makes the 911 model",["Ferrari","Audi","Porsche","BMW"],"C"],
        ["What is the best selling electric car of all time",["Ford F-150 Lightning","Tesla Model S","Tesla Model 3","Nissan Leaf"],"C"],
        ["Which country is home to the company Hyundai",["Japan","China","South Korea","Germany"],"C"],
        ["What fuel is used in a traditional diesel engine",["Gasoline","Kerosene","Diesel","Ethanol"],"C"],
        ["Which car brand is known for its iconic 'Three-Pointed Star' logo",["Jaguar","Mercedes-Benz","Rolls-Royce","Volvo"],"B"]
        ]
    People = [
        ["Who is the CEO of Amazon (2025)",["Jeff Bezos","Andy Jassy","Tim Cook","Elon Musk"],"B"],
        ["Who is the wealthiest Actor (Known for his wrestling career)",["The Rock","George Clooney","Tom Cruise","Brad Pitt"],"A"],
        ["Who is the best Python Professor",["Professor Cox","ChatGPT","Bill Gates","Guido van Rossum"],"A"],
        ["Who was the first person to walk on the moon",["Buzz Aldrin","Yuri Gagarin","Neil Armstrong","Michael Collins"],"C"],
        ["Which American President served the longest term",["George Washington","Franklin D. Roosevelt","Abraham Lincoln","Barack Obama"],"B"]
        ]
    

    # Display Title
    print("\n\n  Welcome to my.....\n\n")
    sleep(1)
    print("        TRIVIA\n")
    sleep(1)
    print("          GAME\n")
    sleep(1)
    
    # Display menu
    menuSelection = 0
    while menuSelection != 3:
        menuSelection = GameMenu()
        
        # If user picked 1 display rules
        if menuSelection == 1:
            print(f"\n{'*'*40}")
            print("\nRULES: Answer trivia questions from a chosen category. Correct answers award 10 points. Incorrect answers subtract 5 points. Achieve the highest score possible out of 50.\n")
            print(f"{'*'*40}\n")
            
        # If user picked 2 play game
        elif menuSelection == 2:
            category = ""
            score = 0
            while category != "A" and category != "B" and category != "C":
                # Prompt for category and validate answer
                category = input("\nPlease choose a category:\nA) Animals\nB) Cars\nC) People\nSelection: ").upper().strip()
            
            qList = []
            if category == "A":
                qList = Animals
                print("Category: Animals Selected")
            elif category == "B":
                qList = Cars
                print("Category: Cars Selected")
            elif category == "C":
                qList = People
                print("Category: People Selected")
                
            
            for ques in qList:
                questionAns = ""
                # Validate input to be A, B, C, or D
                while questionAns not in ["A", "B", "C", "D"]:
                    # Show question and answers
                    print(f"\nQuestion: {ques[0]}")
                    # Options are stored as a list in ques[1]
                    print(f"A) {ques[1][0]}\nB) {ques[1][1]}\nC) {ques[1][2]}\nD) {ques[1][3]}")
                    questionAns = input("Please select your answer (A, B, C, or D): ").strip().upper()
                    
                print(f"\nThat answer is ...")
                sleep(.5)
                
                # If player is correct add 10 points
                if questionAns == ques[2]: # ques[2] holds the correct letter
                    print("\nCorrect! +10 Points.")
                    score += 10
                # If player is incorrect subtract 5 points
                else:
                    print(f"\nIncorrect. The correct answer was {ques[2]}. -5 Points.")
                    score -= 5
                    
                # Display running score
                print(f"\nCurrent Score: {score}/50\n")
                
            # Show score of game
            if score > 30:
                print(f"\nGreat Job {playerName}! You have an excellent knowledge base - Final Score: {score}/50\n")
            elif score > 10:
                print(f"\nNot bad {playerName}! Keep studying up - Final Score: {score}/50\n")
            else:
                print(f"\nReally {playerName}? Maybe try an easier game next time - Final Score: {score}/50\n")

            return score
            
        # If user picked 3 exit back to main menu
        elif menuSelection == 3:
            print("\nThanks for playing Trivia!\n")
            return 0
    
    return 0
# Return: int
# Parameters: 1 string for name
# Purpose: This game will ask the user math questions based on difficulty
def MathGame(playerName):
    # Create lists for difficulty levels
    # Structure: [Question, [A, B, C, D], CorrectIndex (0=A, 1=B, 2=C, 3=D)]
    Easy = [
        ["What is 15 + 7?", ["21", "22", "23", "20"], 1],
        ["The product of 3 and 8 is:", ["11", "24", "25", "23"], 1],
        ["What is 40 divided by 5?", ["8", "7", "9", "10"], 0],
        [r"If a pen costs $2 and a notebook costs $5, how much for both?", ["$5", "$7", "$6", "$8"], 1],
        ["How many sides does a pentagon have?", ["3", "4", "5", "6"], 2],
        ["What is half of 44?", ["22", "20", "14", "40"], 0],
        [r"What is $1/4$ of 20?", ["4", "5", "10", "15"], 1],
        ["If you start with 10 apples and eat 3, how many are left?", ["6", "7", "8", "13"], 1]
    ]
    
    Moderate =  [
        ["The area of a square is 64. What is the side length?", ["16", "32", "8", "4"], 2],
        [r"Calculate $9^2 - 11$.", ["70", "72", "68", "81"], 0],
        ["What is 20% of 150?", ["30", "20", "45", "100"], 0],
        ["The perimeter of a 12x10 office is:", ["120 ft", "44 ft", "164 ft", "22 ft"], 1],
        [r"If $x + 5 = 17$, what is $x$?", ["10", "12", "22", "11"], 1],
        [r"How many minutes are in $3.5$ hours?", ["180", "210", "200", "190"], 1],
        [r"Solve for $y$: $2y - 1 = 15$.", ["7", "8", "16", "9"], 1],
        ["What is the median of the set: 4, 1, 7, 2, 6?", ["4", "7", "2", "5"], 0]
    ]
    
    Hard = [
        [r"If a store marks up an item 25% that originally cost $80, what is the new price?", ["$100", "$95", "$105", "$110"], 0],
        [r"Simplify: $2x(3x^2 + 4)$.", ["$6x^3 + 8$", "$6x^3 + 8x$", "$5x^3 + 8x$", "$6x^2 + 8x$"], 1],
        [r"If a car travels 60 miles in 45 minutes, what is its speed in mph?", ["75", "80", "90", "60"], 0],
        ["What is the next number in the sequence: 1, 4, 9, 16, ...", ["20", "25", "36", "30"], 1],
        [r"What is the approximate value of $\pi$ (pi) to two decimal places?", ["3.14", "3.16", "3.10", "3.41"], 0],
        ["How many combinations of 2 items can be chosen from 5 distinct items?", ["5", "10", "20", "15"], 1],
        [r"If a triangle has angles $40^\circ$ and $60^\circ$, what is the third angle?", [r"$80^\circ$", r"$90^\circ$", r"$100^\circ$", r"$120^\circ$"], 0],
        ["A number divided by 3, then added to 5, equals 9. What is the number?", ["12", "4", "18", "9"], 0]
    ]

    # Display Title
    print("\n\n  Welcome to my.....\n\n")
    sleep(1)
    print("          MATH\n")
    sleep(1)
    print("          GAME\n")
    sleep(1)
    
    menuSelection = 0
    while menuSelection != 3:
        menuSelection = GameMenu()
        
        if menuSelection == 1:
            print(f"\n{'*'*40}")
            print("\nAnswer 5 math questions correctly to win points. Select a difficulty: Easy (8 questions), Moderate (8 questions), or Hard (8 questions).")
            print("One point per correct answer.")
            print(f"{'*'*40}\n")
            
        elif menuSelection == 2:
            difficulty = ""
            score = 0
            while difficulty != "E" and difficulty != "M" and difficulty != "H":
                difficulty = input("\nChoose Difficulty: (E)asy, (M)oderate, (H)ard: ").upper().strip()
                
            qList = []
            if difficulty == "E":
                qList = Easy
                print("Difficulty: Easy Selected")
            elif difficulty == "M":
                qList = Moderate
                print("Difficulty: Moderate Selected")
            elif difficulty == "H":
                qList = Hard
                print("Difficulty: Hard Selected")
                
            correct_letters = ['A', 'B', 'C', 'D']
            
            for ques in qList:
                ans = ""
                while ans not in ["A", "B", "C", "D"]:
                    print(f"\nSolve: {ques[0]}")
                    
                    # Mapping array elements to A, B, C, D
                    print(f"A) {ques[1][0]}\nB) {ques[1][1]}\nC) {ques[1][2]}\nD) {ques[1][3]}") 
                    ans = input("Your Answer: ").upper().strip()
                
                # The correct answer is the letter corresponding to the index stored in ques[2]
                correct_letter = correct_letters[ques[2]]
                
                if ans == correct_letter: 
                    print("\nCorrect! +1 point.")
                    score += 1
                else:
                    print(f"\nIncorrect. The correct answer was {correct_letter}) {ques[1][ques[2]]}")
            
            print(f"\n{playerName}, you got {score}/{len(qList)} questions correct.\n")

            return score
            
        elif menuSelection == 3:
            print("\nThanks for playing the Math Game!\n")
            return 0
    
    return 0
# Main Function           
def main():
    # Declare and initialize variables
    # The variable storing the name is 'name'
    name = menuChoice = ""
    total_arcade_score = 0
    
    # 1. Get the player's name ONCE at the start
    print("*** Welcome to my Final Project Mini-Game Arcade! ***")
    
    name = input("Please enter your name to start: ")
    
    print(f"\nHi {name}, are you ready to play...\n")
    sleep(.5)
    
    while menuChoice != "5":
        # Display Menu
        print("\n--------------------------------")
        print(f" ARCADE MENU, {name}") 
        print(f" Score: {total_arcade_score} points")
        print("________________________________")
        print("1. Dice Game: Guess The Roll")
        print("2. Card Game: High Card Wins")
        print("3. Trivia Game")
        print("4. Math Game")
        print("5. EXIT ARCADE")
        print("________________________________")

        menuChoice = input("Please select from the menu: ")

        game_score = 0
        
        # If menu selection is 1 call dice game
        if menuChoice == "1":
            print("Oh good selection...let's play!")
            sleep(.5)
            game_score = GuessTheRoll()
            total_arcade_score += game_score
            
        # If menu selection is 2 call high card wins game
        elif menuChoice == "2":
            game_score = HighCardWins(name)
            total_arcade_score += game_score
            
        # If menu selection is 3 call trivia game
        elif menuChoice == "3":
            game_score = TriviaGame(name)
            total_arcade_score += game_score
            
        # If menu selection is 4 call math game
        elif menuChoice == "4":
            game_score = MathGame(name)
            total_arcade_score += game_score
            
        # If menu selection is 5 end game with outro
        elif menuChoice == "5":
            print(f"\nThanks {name} for playing my game!")
            
        else:
            print("Please select only 1 - 5 from the menu")

if __name__ == "__main__":

    
    main()



    A B C D E F G H I
    +-+-+-+-+-+-+-+-+
1- | | | | | | | | | |
2- | | | | | | | | | |
3- | | | | | | | | | |
4- | | | | | | | | | |
5- | | | | | | | | | |
6- | | | | | | | | | |
7- | | | | | | | | | |
8- | | | | | | | | | |
9- | | | | | | | | | |



# Helper function to place ships randomly
# Return: list of lists (the game board with ships)
# Parameters: board_size (int), num_ships (int), max_ship_size (int)
# Purpose: Randomly places ships of random sizes (1-max_ship_size) on the board
def place_ship(board, num_ships, max_ship_size):
    # BOARD_SIZE here refers to the number of rows (8 or 9)
    # The number of columns is len(board[0]) (9)
    size_rows = len(board)
    size_cols = len(board[0])
    ships_placed = 0
    
    # Place multiple ships
    while ships_placed < num_ships:
        # Determine ship size randomly (1 to max_ship_size)
        ship_size = randint(1, max_ship_size)
        # Determine orientation (0 for horizontal, 1 for vertical)
        orientation = randint(0, 1)

        if orientation == 0:  # Horizontal
            # Max start row is size_rows - 1
            start_row = randint(0, size_rows - 1)
            # Max start col is size_cols - ship_size
            start_col = randint(0, size_cols - ship_size)
            
            # Check if position is valid (no overlap)
            valid = True
            for i in range(ship_size):
                # Check for 'X' (ship)
                if board[start_row][start_col + i] != ' ':
                    valid = False
                    break
            
            # Place ship if valid
            if valid:
                for i in range(ship_size):
                    board[start_row][start_col + i] = 'X' # 'X' marks a ship part
                ships_placed += 1
                
        else:  # Vertical
            # Max start row is size_rows - ship_size
            start_row = randint(0, size_rows - ship_size)
            # Max start col is size_cols - 1
            start_col = randint(0, size_cols - 1)
            
            # Check if position is valid (no overlap)
            valid = True
            for i in range(ship_size):
                # Check for 'X' (ship)
                if board[start_row + i][start_col] != ' ':
                    valid = False
                    break
            
            # Place ship if valid
            if valid:
                for i in range(ship_size):
                    board[start_row + i][start_col] = 'X'
                ships_placed += 1
                
    return board

# Return: int
# Parameters: 1 string for name
# Purpose: Allows the user to play a simplified game of Battleship against the computer.
def BattleShip(playerName):
    # Constants for a 9x9 grid (A-I and 1-9)
    BOARD_ROWS = 9
    BOARD_COLS = 9
    NUM_SHIPS = 3
    MAX_SHIP_SIZE = 3 
    MAX_SHOTS = 25 

    # Declare and initialize variables
    menuSelection = 0
    
    # Purpose: To print the game board visually
    def gameBoard(board, show_ships=False):
        # Constants for board dimensions
        BOARD_ROWS = len(board)
        BOARD_COLS = len(board[0])
        
        # 1. Print Column Headers (A|B|C|...)
        header = "  "
        for i in range(BOARD_COLS):
            header += f"{chr(ord('A') + i)}|"
        print(header.rstrip('|')) 
        
        # 2. Print Separator Line (+-+-+...)
        separator = " " + "+-" * BOARD_COLS + "+"
        print(separator)

        # 3. Print Rows (1-| | |...)
        for r in range(BOARD_ROWS):
            # Handles 1-9 rows for the prefix
            row_display = f"{r + 1}-|"
            
            for c in range(BOARD_COLS):
                cell = board[r][c]
                
                # Determine the symbol to display
                display_symbol = ' ' # Default (water/empty)
                
                # Check for 'X' (Ship)
                if cell == 'X' and not show_ships:
                    display_symbol = ' ' # Hide the ship
                elif cell == 'X' and show_ships:
                    display_symbol = 'X' # Show the ship location
                elif cell == 'H':
                    display_symbol = '-' # Hit symbol is '-'
                elif cell == 'M':
                    display_symbol = '/' # Miss symbol is '/'
                
                row_display += f"{display_symbol}|"
                
            print(row_display.rstrip('|')) 
            
        # 4. Print Separator Line again
        print(separator)


    # Display Title
    print("\n\n  Welcome to my Battleship game!\n\n")
    sleep(1)
    print("        BATTLE\n")
    sleep(1)
    print("        SHIP\n")
    sleep(1)

    while menuSelection != 3:
        # Display menu and prompt for choice
        menuSelection = GameMenu()

        # If user picked 1 display rules
        if menuSelection == 1:
            print(f"\n{'*'*40}")
            # Updated rules to reflect 'X' as ship symbol
            print("\nRULES: The computer secretly places 3 ships ('X', 1-3 segments long) on a 9x9 grid (A1 to I9).")
            print("Your goal is to sink all segments by guessing coordinates (e.g., C5, I2).")
            print(f"You have {MAX_SHOTS} shots. Win for +10 points, lose for -5 points.")
            print("Legend: ' ' = Water, '/' = Miss, '-' = Hit.")
            print(f"{'*'*40}\n")
            
        # If user picked 2 play game
        elif menuSelection == 2:
            # Game setup
            target_board = [[' ' for _ in range(BOARD_COLS)] for _ in range(BOARD_ROWS)]
            display_board = [[' ' for _ in range(BOARD_COLS)] for _ in range(BOARD_ROWS)]
            
            # Place ships (now using 'X')
            target_board = place_ship(target_board, NUM_SHIPS, MAX_SHIP_SIZE)
            
            # Count max hits by counting 'X' segments
            max_hits = sum(row.count('X') for row in target_board)
            total_hits = 0
            shots_left = MAX_SHOTS
            
            print(f"\nComputer has placed {NUM_SHIPS} ships with a total of {max_hits} segments. Start firing!")
            
            # Game loop
            while total_hits < max_hits and shots_left > 0:
                print(f"\nShots Remaining: {shots_left}")
                print(f"Hits: {total_hits}/{max_hits}")
                gameBoard(display_board) 
                
                guess = input(f"Enter coordinates (e.g., A1 to {chr(ord('A') + BOARD_COLS - 1)}{BOARD_ROWS}): ").upper().strip()
                
                # ... (Input validation code remains the same) ...
                valid_cols = chr(ord('A') + BOARD_COLS - 1)
                if len(guess) < 2 or len(guess) > 3 or not ('A' <= guess[0] <= valid_cols):
                    print(f"Invalid input format or out of range. E.g., A1 to {valid_cols}{BOARD_ROWS}.")
                    continue
                
                try:
                    col_letter = guess[0]
                    col = ord(col_letter) - ord('A')
                    row = int(guess[1:]) - 1
                except ValueError:
                    print(f"Invalid input format. E.g., A1 to {valid_cols}{BOARD_ROWS}.")
                    continue

                if not (0 <= row < BOARD_ROWS and 0 <= col < BOARD_COLS):
                    print(f"Coordinates are out of bounds. E.g., A1 to {valid_cols}{BOARD_ROWS}.")
                    continue
                
                # Check for duplicate shot
                if display_board[row][col] != ' ':
                    print("\nYou already shot there! That shot doesn't count against your remaining shots.")
                    continue
                
                shots_left -= 1

                # Check the guess (Checking for 'X')
                if target_board[row][col] == 'X':
                    print("\n\n*** You've been hit ***") 
                    display_board[row][col] = 'H' # Stores 'H' internally, displayed as '-' by gameBoard
                    total_hits += 1
                else:
                    print("\n\n*** MISS! ***")
                    display_board[row][col] = 'M' # Stores 'M' internally, displayed as '/' by gameBoard
            
            # Game over
            final_score = 0
            if total_hits == max_hits:
                print(f"\n\nCONGRATULATIONS {playerName}! You sunk all the ships!")
                print("You earned 10 points for a victory!")
                final_score = 10
            else:
                print(f"\n\nGAME OVER! You ran out of shots.")
                print(f"You only managed {total_hits} out of {max_hits} hits.")
                print("You lose 5 points from your score.")
                final_score = -5
            
            print("\nThe computer's board was:")
            # Reveal final board
            gameBoard(target_board, show_ships=True)
            
            return final_score
            
        # If user picked 3 exit back to main menu
        elif menuSelection == 3:
            print("\nThanks for playing Battleship!\n")
            return 0
            
    return 0
