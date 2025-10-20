"""
File:    jmps_and_jlts.py
File:    jmps_and_hlts.py
Author:  Somtochi Izugbara
Date:    10/15/2025
Section: 44
E-mail:  sizugba1@umbc.edu
Description:
Description: A version of chutes and ladders/snakes and ladders with a few modifications.
"""
  

"""
    Ones and Zeros
"""

import random

GRID_WIDTH = 8
GRID_HEIGHT = 3
DICE_SIDES = 6

# assigns the size from the user input
def assign_size(size_and_seed):
    # assigns the length from user input
    parts = size_and_seed.split()
    length = int(parts[0])
    return length

# assigns the seed from the user input
def assign_seed(size_and_seed):
    # assigns the seed from user input
    parts = size_and_seed.split()
    the_seed = int(parts[-1])
    return the_seed

def generate_random_map(length, the_seed=0):
    """
        :param length - the length of the map
        :param the_seed - the seed of the map
        :return: a randomly generated map based on a specific seed, and length.
    """
    if the_seed:
        random.seed(the_seed)
    map_list = []
    for _ in range(length - 2):
        random_points = random.randint(1, 100)
        random_position = random.randint(0, length - 1)
        map_list.append(random.choices(['nop', f'add {random_points}', f'sub {random_points}', f'mul {random_points}', f'jmp {random_position}', 'hlt'], weights=[5, 2, 2, 2, 3, 1], k=1)[0])

    return ['nop'] + map_list + ['hlt']


def make_grid(table_size):
    """
    :param table_size: this needs to be the length of the map
    :return: returns a display grid that you can then modify with fill_grid_square (it's a 2d-grid of characters)
    """
    floating_square_root = table_size ** (1 / 2)

    int_square_root = int(floating_square_root) + (1 if floating_square_root % 1 else 0)
    table_height = int_square_root
    if int_square_root * (int_square_root - 1) >= table_size:
        table_height -= 1

    the_display_grid = [[' ' if j % GRID_WIDTH else '*' for j in range(GRID_WIDTH * int_square_root + 1)]
                        if i % GRID_HEIGHT else ['*' for j in range(GRID_WIDTH * int_square_root + 1)]
                        for i in range(table_height * GRID_HEIGHT + 1)]
    return the_display_grid


def fill_grid_square(display_grid, size, index, message):
    """
    :param display_grid:  the grid that was made from make_grid
    :param size:  this needs to be the length of the total map, otwhatherwise you may not be able to place things correctly.
    :param index: the index of the position where you want to display the message
    :param message: the message to display in the square at position index, separated by line returns.
    """
    floating_square_root = size ** (1 / 2)
    int_square_root = int(floating_square_root) + (1 if floating_square_root % 1 else 0)
    table_row = index // int_square_root
    table_col = index % int_square_root

    if table_row % 2 == 0:
        column_start = GRID_WIDTH * table_col
    else:
        column_start = GRID_WIDTH * (int_square_root - table_col - 1)

    for r, message_line in enumerate(message.split('\n')):
        for k, c in enumerate(message_line):
            display_grid[GRID_HEIGHT * table_row + 1 + r][column_start + 1 + k] = c

def roll_dice():
    """
        Call this function once per turn.

        :return: returns the dice roll
    """
    return random.randint(1, DICE_SIDES)


# handles the math commands
def math_inst(instruction, current_score):
    if 'add' in instruction:
        lst = instruction.split()
        current_score += int(lst[-1])

    elif 'sub' in instruction:
        lst = instruction.split()
        current_score -= int(lst[-1])

    elif 'mul' in instruction:
        lst = instruction.split()
        current_score *= int(lst[-1])
    return current_score


# handles the jump command
def jump_inst(instruction, current_position):
    if 'jmp' in instruction:
        lst = instruction.split()
        current_position = int(lst[-1])
    return current_position


# runs the game
def play_game(game_map):
    # initial position, score, and game state
    position = 0
    score = 0
    game_over = False

    # checks if game_over is True
    while not game_over:
        # saves the number from roll_dice to roll and adds that to position
        # uses modulo to loop through the map
        roll = roll_dice()
        position = (roll + position) % len(game_map)

        # checks is used to see if a turn is over
        # the statement for 'jmp' doesn't have one due to rules
        checks = True

        # if one is false, rolls dice
        while checks and not game_over:
            # the position on the board the player is at
            instruction = game_map[position]

            # uses math_inst funtion to adjust score
            if 'add' in instruction or 'sub' in instruction or 'mul' in instruction:
                score = math_inst(instruction, score)
                print(f'Pos: {position} Score: {score}, instruction {instruction} Rolled: {roll}')
                checks =  False

            # uses jump_inst funtion to handle change in position
            # doesn't include the check switch because of game rules
            elif 'jmp' in instruction:
                position_og = position
                position = jump_inst(instruction, position)
                print(f'Pos: {position_og} Score: {score}, instruction {instruction} Rolled: {roll}')

            # does nothing
            elif 'nop' in instruction:
                print(f'Pos: {position} Score: {score}, instruction {instruction} Rolled: {roll}')
                checks =  False

            # ends game by setting game_over to True
            elif 'hlt' in instruction:
                checks =  False
                game_over = True
                print(f'Pos: {position} Score: {score}, instruction {instruction} Rolled: {roll}')
                print(f'Final Pos: {position} Final Score: {score}, Instruction hlt')


if __name__ == "__main__":

    play_again = 'yes'

    while play_again == 'yes':
        # gets the size and seed
        size_and_seed = input("Board Size and Seed: ")
        # puts the user's size and seed in a variable
        board_size = assign_size(size_and_seed)
        seed = assign_seed(size_and_seed)
        # makes an empty grid from provided funtion
        empty_grid = make_grid(board_size)
        # uses the seed and board game size to create what's on the map
        game_map = generate_random_map(board_size, seed)

        # iterates through each position on the board because it's in a list
        # uses game map and the empty grid to know what to fill in
        for i in range(board_size):
            fill_grid_square(empty_grid, board_size, i, f"{i}\n{game_map[i]}")

        # prints completed board
        for row in empty_grid:
            print(''.join(row))

        # plays the game
        play_game(game_map)
        # asks to play again
        play_again = input("Do you want to play again? ")