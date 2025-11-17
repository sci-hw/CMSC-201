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
                board[row][col] = f"R{red[index]}    "
                index += 1
            else:
                return 
            
def tactego(pieces_file, length, width):
    selecting_file(pieces_file)
    r_pieces = []
    b_pieces = []
    with open(pieces_file, "r") as file:
        for line in file:
            parts = line.split()
            power = parts[0]
            amount = parts[1]
            for a in range(int(amount)):
                r_pieces.append(power)
                b_pieces.append(power)

    random.shuffle(r_pieces)
    random.shuffle(b_pieces)

    top_board = " "
    for num in range(width):
        top_board += f"     {num}"
    print(top_board)

    board = empty_board(length, width)
    populatete_board(r_pieces, r_pieces, board)

    for row in range(len(board)):
        print(f"    {row} {"".join(board[row])}")
            
if __name__ == '__main__':
    random.seed(input('What is seed? '))
    file_name = input('What is the filename for the pieces? ')
    length = int(input('What is the length? '))
    width = int(input('What is the width? '))
    tactego(file_name, length, width)