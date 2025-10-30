EMPTY = " "
EXIT = "done"
PLAYER_RED = "R"
PLAYER_YELLOW = "Y"

def print_board(board):
    for row in board:
        print(board)

def generate_board(n):
    row_count = (n*2)-2
    column_count = (n*2)-1

    board = []
    for i in range(row_count):
        new_row = []
        for j in range(column_count):
            new_row.append(EMPTY)
        board.append(new_row)
    return board

def play_game(board, n):
    print_board(board)
    player = PLAYER_RED
    while True:
        n = int(input(f'What column? {player}'))
        last_valid = -1
        

def check_win(board, player, n):
    pass

def test_win():
    pass
    
if __name__ == "__main__":
    n = int(input("Connect how many (N)? >> "))
    board = generate_board(n)
    play_game(board, n)