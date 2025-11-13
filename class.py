def sum_ascending(L):

    m = []
    m_sum = 0
    for lst in L:
        tm = 0
        for num in lst:
            tm += num
        if tm  > m_sum:
            m = lst
            m_sum = tm
    return m
L = [[1, 2, 3, 4000], [10, 50, 100, 1000, 2], [], [3]]

print(sum_ascending(L))