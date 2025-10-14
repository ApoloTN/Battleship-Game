import random

"""COMP 1005/1405 Section [Code] - Assignment [Number]

Project Details:
    Name: Daeshawn Henry
    Student #: 101346405
    Date Created: [2024-11-08]
"""
totalScore = 0

def addShip(board, numShips):
    size = len(board)
    placed_ships = 0
    while placed_ships < numShips:
        randomX = random.randint(0, size - 1)
        randomY = random.randint(0, size - 1)
        if board[randomX][randomY] == "~":
            board[randomX][randomY] = "S"
            placed_ships += 1

def checkSetUpError(size, numShips):
    if size < 4 or size > 12 or numShips < 1 or numShips > size:
        print("Invalid board size or number of ships, please enter a board size in this range; (4-12)\n& a ship range less than the board size!")
        return True
    return False

def checkFireError(board, row, col):
    if 0 <= row < len(board) and 0 <= col < len(board):
        return False
    print("Coordinates out of range. Please enter valid coordinates.")
    return True

def createBoard(size):
    return [["~" for _ in range(size)] for _ in range(size)]

def displayBoard(board, round=True):
    for row in board:
        if round:
            print(' '.join(['~' if cell == 'S' else cell for cell in row]))
        else:
            print(' '.join(row))
def fireShot(board, row, col):
    if board[row][col] == 'H':
        print("You already hit this location. Please choose a different spot.")
        return False
    elif board[row][col] == 'S':
        board[row][col] = 'H'
        print("Hit!")
        return True
    elif board[row][col] == 'M':
        print("You already shot there, please choose a different location")
        return False
    else:
        board[row][col] = 'M'
        print("Miss!")
        return False

def playRound(board, numShips):
    shots = 0
    hits = 0
    while shots < len(board) * 2:
        try:
            shot = input("Enter row and column to take a shot (e.g., '2 3') or 'quit' to end: ").lower()
            if shot == 'quit':
                break
            row, col = map(int, shot.split())
            if not checkFireError(board, row, col):
                if fireShot(board, row, col):
                    hits += 1
                shots += 1
                displayBoard(board)
        except ValueError:
            print("Invalid entry, please enter coordinates as two numbers separated by a space.")
    print(f"End of round. You scored {hits}/{numShips} hit(s).")
    displayBoard(board, False)
    return hits

def setUpRound():
    while True:
        try:
            size = int(input("Enter the size of the board: "))
            numShips = int(input("Enter the number of ships: "))
            if not checkSetUpError(size, numShips):
                break
            else:
                print("Please enter valid values for the board size and number of ships.")
        except:
            print("Error!")
        
    board = createBoard(size)
    addShip(board, numShips)
    return board, numShips

def main():
    currentRound = 0
    numRounds = 0
    while numRounds <= 0:
        try:
            numRounds = int(input("Enter the number of rounds of Battleship you want to play: "))
            global totalScore
        except:
            print("Error, Invalid entry!")
            
    while currentRound < numRounds:
        print(f"\nRound {currentRound + 1}:\n")
        board, numShips = setUpRound()
        hits = playRound(board, numShips)
        totalScore += hits
        currentRound += 1

    print(f"\nFinal Score after {numRounds} round(s) is {totalScore} out of {numShips * numRounds}.")
    return

if __name__ == '__main__':
    main()
