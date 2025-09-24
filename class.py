
point = 0
choice = input("What type of soup: ")
while "soup" not in choice:
  point += 1
  choice = input(f"What type of soup?{ "!" * (point)} ")




