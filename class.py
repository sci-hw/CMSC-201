def swap(list, a, b):
    swap = list[a]
    list[a] = list[b]
    list[b] = swap

def merge_sort(list):
    # base
    if len(list) <= 1:
        return list
    else:
        middle = len(list) // 2 
        left = list[:middle]
        right = list[middle:]

        left_sorted = merge_sort(left)
        right_sorted = merge_sort(right)

        return merge(left_sorted, right_sorted)

def merge(left_half, right_half,):
    result = []



def quick_sort(list):
    # base
    if len(list) <=1:
        return list

    pivot = list[0]
    small = []
    big = []

    for i in range(1, len(list)):
        if list[i] < pivot:
            small.append(list[i])
        else:
            big.append(list[i])

    small = quick_sort(small)
    big = quick_sort(big)

    return small + [pivot] + big

lst = [1,4,7,3,7,9,22,1,4,12,2,66,62,12,45,2,3]
print(quick_sort(lst))