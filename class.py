

L = [2, 4, 6, 8, 10]

def add_evens(L):
    even_sum = 0
    
    for num in L:
        if num % 2 == 0:
            even_sum += num
    print(even_sum)  # make sure this is aligned with the 'for' loop
add_evens(L)