
from random import randrange

def display_board(board):
    # The function accepts one parameter containing the board's current status
    # and prints it out to the console.

    for i in range(3):
        print(3*"+-------"+"+")
        print(3*"|       "+"|")
        print(f"|   {board[i][0]}   |"+f"   {board[i][1]}   |"+f"   {board[i][2]}   |")
        print(3*"|       "+"|")
    print(3*"+-------"+"+")
    return board


def enter_move(board):
    # The function accepts the board's current status, asks the user about their move, 
    # checks the input, and updates the board according to the user's decision.
    free_spots = make_list_of_free_fields(board)
    if len(free_spots) == 0:
        
        if victory_for(board, 'X') or victory_for(board, 'O'):
            return  
        else:
            print("It's a draw!")
            return
    while True:
        display_board(board)
        free_spots = make_list_of_free_fields(board)

        try:
            user_input = int(input("Please select a free number and make your play: "))
            
            if user_input < 1 or user_input > 9:
                print("Choose a free spot between 1 and 9")
                continue
            row = (user_input - 1) // 3
            col = (user_input - 1) % 3

            if (row, col) in free_spots:
                board[row][col] = "O"
                break
            else:
                print("Please choose a free spot, this one is taken")

        except ValueError:
            print("Please enter a valid number")
 
    
    

def make_list_of_free_fields(board):
    frees = []
    for i in range(3):
        for j in range(3):
            if board[i][j] != 'X' and board[i][j] != 'O':
                frees.append((i, j))
    
    return frees

def victory_for(board, sign):
    # The function analyzes the board's status in order to check if 
    # the  player using 'O's or 'X's has won the game
    
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] == sign:
            print(f"Player with the {sign} sign wins!")
            return sign
    for j in range(3):
        if board[0][j] == board[1][j] == board[2][j] == sign:
            print(f"Player with the {sign} sign wins!")
            return sign
    if board[0][0] == board[1][1] == board[2][2] == sign:
        print(f"Player with the {sign} sign wins!")
        return sign
    if board[0][2] == board[1][1] == board[2][0] == sign:
        print(f"Player with the {sign} sign wins!")
        return sign
    return None

    

def draw_move(board):
    frees = make_list_of_free_fields(board)
    if not frees:
        return
   
    
    while True:
        num = randrange(1, 10)
        r = (num - 1) // 3
        c = (num - 1) % 3
        if (r, c) in frees:
            board[r][c] = 'X'
            break  



board = [[1,2,3], [4,5,6], [7,8,9]]
while True:
    # Human turn
    enter_move(board)
    if victory_for(board, 'O') or not make_list_of_free_fields(board):
        break
    
    # Computer turn  
    draw_move(board)
    if victory_for(board, 'X') or not make_list_of_free_fields(board):
        break

display_board(board)