ar = [[11, 2, 4], [4, 5, 6], [10, 8, -12]]


def square(num, arr):
    a = []
    b = []
    for i, n in zip(arr, range(num)):
        a.append(i[n])
        b.append(i[(num-1)-n])
    print(abs(sum(a) - sum(b)))


square(3, ar)
