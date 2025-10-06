L = [1, 5, 2, 8, 7, 20]

def add_evens(L):
    sum = 0

    for num in L:
        if num % 2 == 0:

            sum += num

    return sum

print(add_evens(L))