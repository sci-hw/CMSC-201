"""
File:    tactego.py
Author:  Somtochi Izugbara
Date:    11/13/2025
Section: 44
E-mail:  sizugba1@umbc.edu
Description: A version of stratego with a few modifications.
"""
import random

# this function takes a file, and adds the amount of pieces needed to the pieces list, then returns the list

def selecting_file(piece_file):
    pieces = []
    with open(piece_file, 'r') as file:
        for line in file:
            # index 0 is the power level and index 1 is the amount that power level contains
            parts = line.split()
            power = parts[0]
            amount = parts[1]
            for a in range(int(amount)):
                pieces.append(power)
    return pieces

# this funtion creats 2d list based of the length and width provided and saves it to board, then returns board
def empty_board(length, width):
    board = []
    for row in range(length):
        current_row = []
        for col in range(width):
            current_row.append("  ")
        board.append(current_row)
    return board

# this function adds the pieces to the board
def populatete_board(red, blue, board):
    index = 0
    for row in range(len(board)):
        for col in range(len(board[row])):
            if index < len(red):
                board[row][col] = f"R{red[index]}"
                index += 1
    # reset the index            
    index = 0
    for row in range(len(board) - 1, -1, -1):
        for col in range(len(board[0])):
            if index < len(blue):
                board[row][col] = f"B{blue[index]}"
                index += 1

# this function makes the top of the board
def top_board(width):
    top = " "
    for num in range(width):
        top += f"     {num}"
    print(top)

# this function makes sure the users space they move a piece to is 1 space orthogonal or diagonal
def valid_move(piece_row, piece_col, dest_row, dest_col, board, player):
    # checks every space around the origin (piece row and col) if subtracted by chosen destination, if either are greater than one
    if abs(dest_row - piece_row) > 1 or abs(dest_col - piece_col) > 1:
        return False
    # makes sure you can't move onto your own piece
    target = board[dest_row][dest_col]
    if target != "  " and target[0] == player:
        return False

    return True

# this function checks if any team still has remaining flags. once a team loses it's flags, it loses
def check_win(board):
    red_flags = False
    blue_flags = False

    for row in board:
        for space in row:
            if "RF" in space:
                red_flags = True
            elif "BF" in space:
                blue_flags = True

    if not red_flags:
        top_board(width)
        for row in range(len(board)):
            print(f"    {row} " + '    '.join(board[row]))
        print("B has won the game")
        return True

    elif not blue_flags:
        top_board(width)
        for row in range(len(board)):
            print(f"    {row} " + '    '.join(board[row]))
        print("R has won the game")
        return True

    return False

# main game play loop
def tactego(pieces_file, length, width):
    # assigns file pieces
    pieces = selecting_file(pieces_file)
    # copies the list into red and blue pieces
    r_pieces = []
    b_pieces = []
    r_pieces = list(pieces)
    b_pieces = list(pieces)
    # shuffles the lists
    random.shuffle(r_pieces)
    random.shuffle(b_pieces)

    # assigns the board and populates it
    board = empty_board(length, width)
    populatete_board(r_pieces, b_pieces, board)

    #checks if the game is over
    game_over = False
    # whos turn it is
    current_player = "R"
    # main game loop
    while not game_over:
        # calls function to print the top of the board
        top_board(width)
        # displays the rest of the board
        for row in range(len(board)):
            print(f"    {row} " + '    '.join(board[row]))

        # selecting a piece
        legal_piece = False
        while not legal_piece:
            # splits the user's current position input and gets the piece from that board
            piece_p = input("Select Piece to Move by Position >> ")
            piece_coord = piece_p.split()
            piece_row = int(piece_coord[0])
            piece_col = int(piece_coord[1])
            piece = board[piece_row][piece_col]

            # stops the movement of flags and makes sure player actually moves a piece and it's his team's
            if "F" in piece or piece == "  " or piece[0] != current_player or "M" in piece:
                print("You must select a starting position with one of your pieces, not a flag or mine.")
            else:
                legal_piece = True

        # checking if the move is allowed
        legal_move = False
        while not legal_move:
            # splits the user's target position input
            piece_move = input("Select Position to move Piece >> ")
            move_coord = piece_move.split()
            move_row = int(move_coord[0])
            move_col = int(move_coord[1])

            # uses function to check if the move is allow
            # if it's legal, the while loop breaks
            if valid_move(piece_row, piece_col, move_row, move_col, board, current_player):
                legal_move = True
            else:
                print("Invalid move, try again: must be one space away.")

        # clear space when if it's valid
        board[piece_row][piece_col] = "  "

        # where the piece wants to go
        target = board[move_row][move_col]

        # if the space is the flag, it is captured
        if "F" in target:
            board[move_row][move_col] = piece

            # checks if they are any remaining flags
            if check_win(board):
                game_over = True
        # if space is empty, piece moves there
        elif "R" not in target and "B" not in target:
            board[move_row][move_col] = piece
        else:
            # attacker is the current piece being moved
            # defender is the piece in the spot the attack want's to g to
            attacker = piece
            defender = target

            # sapper wins against mine
            if "S" in attacker and "M" in defender:
                board[move_row][move_col] = attacker
            # mine removes itself and whatever touched it
            elif "M" in defender:
                board[piece_row][piece_col] = "  "
                board[move_row][move_col] = "  "
            # assassin wins anything it attacks
            elif "A" in attacker:
                board[move_row][move_col] = attacker
            # assassin and sapper both always lose if attacked
            elif "A" in defender or "S" in defender:
                board[move_row][move_col] = attacker
            # sapper always loses if it attacks something
            elif "S" in attacker:
                board[piece_row][piece_col] = "  "
            else:
                # for non special pieces
                piece_atk = int(piece[1:])
                piece_def = int(target[1:])
                if piece_atk >= piece_def:
                    board[move_row][move_col] = attacker
                else:
                    board[piece_row][piece_col] = "  "

        # swaps turns
        if current_player == "R":
            current_player = "B"
        else:
            current_player = "R"

if __name__ == '__main__':
    random.seed(input('What is seed? '))
    file_name = input('What is the filename for the pieces? ')
    length = int(input('What is the length? '))
    width = int(input('What is the width? '))
    tactego(file_name, length, width)