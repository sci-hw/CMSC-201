def selecting_file(piece_file):
    pieces = []
    with open(piece_file, 'r') as file:
        for line in file:
            parts = line.split()
            power = parts[0]
            amount = parts[1]
            for a in range(int(amount)):
                pieces.append(power)
    return pieces

file_name = input('What is the filename for the pieces? ')
print(selecting_file(file_name))