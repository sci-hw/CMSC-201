"""
File:    tactego.py
Author:  Somtochi Izugbara
Date:    11/13/2025
Section: 44
E-mail:  sizugba1@umbc.edu
Description:   
"""
import random

def selecting_file(pieces_file):
    with open(pieces_file, 'w') as file:
        if pieces_file == 'small_game.pieces':
            file.write("5 1\n3 1\n2 2\n1 3\nF 1")
        elif pieces_file == 'basic.pieces':
            file.write("10 1\n9 1\n8 2\n7 3\n6 4\n5 4\n3 6\n2 8\n1 10\nF 1")

def empty_board(length, width):
    board = []
    for row in range(length):
        current_row = []
        for col in range(width):
            current_row.append(" ")
        board.append(current_row)
    return board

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

def top_board(width):
    top = " "
    for num in range(width):
        top += f"     {num}"
    print(top)

def valid_move(piece_row, piece_col, dest_row, dest_col, board, player):
    if abs(dest_row - piece_row) > 1 or abs(dest_col - piece_col) > 1:
        return False
    
    target = board[dest_row][dest_col]
    if target != "  " and target[0] == player:
        return False
    
    return True

def tactego(pieces_file, length, width):
    
    selecting_file(pieces_file)
    pieces = []
    r_pieces = []
    b_pieces = []
    with open(pieces_file, "r") as file:
        for line in file:
            parts = line.split()
            power = parts[0]
            amount = parts[1]
            for a in range(int(amount)):
                pieces.append(power)

    r_pieces = list(pieces)
    b_pieces = list(pieces)

    random.shuffle(r_pieces)
    random.shuffle(b_pieces)

    board = empty_board(length, width)
    populatete_board(r_pieces, b_pieces, board)
    
    game_over = False
    current_player = "R"
    print(current_player)

    while not game_over:
        top_board(width)
        for row in range(len(board)):
            print(f"    {row} " + '    '.join(board[row]))

        # selecting a piece
        legal_piece = False
        while not legal_piece:
            piece_p = input("Select Piece to Move by Position >> ")
            piece_coord = piece_p.split()
            piece_row = int(piece_coord[0])
            piece_col = int(piece_coord[1])
            piece = board[piece_row][piece_col]

            if "F" in piece:
                print("You must select a starting position with one of your pieces, not a flag.")
            elif piece == "  " or piece[0] != current_player:
                print("Invalid piece selected.")
            else:
                legal_piece = True

        print(piece)

        # checking if the move is allowed
        legal_move = False
        while not legal_move:
            piece_move = input("Select Position to move Piece >> ")
            move_coord = piece_move.split()
            move_row = int(move_coord[0])
            move_col = int(move_coord[1])

            if valid_move(piece_row, piece_col, move_row, move_col, board, current_player):
                legal_move = True
            else:
                print("Invalid move, try again: must be one space away.")

        # clear space when if it's valid
        board[piece_row][piece_col] = "  "

        # where the piece wants to go
        target = board[move_row][move_col]

        # if space is empty, piece moves there
        # if space has an enemy piece, initiate combat
        if "R" not in target or "B" not in target:
            board[move_row][move_col] = piece
        else:
            if "F" in target:
                board[move_row][move_col] = piece
                print(f"{current_player} has won the game")
                game_over = True
            else:
                piece_atk = int(piece[1:])
                print(piece_atk)
                piece_def = int(target[1:])
                print(piece_def)

                if piece_atk >= piece_def:
                    board[move_row][move_col] = piece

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