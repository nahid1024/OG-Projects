ar = [-4, 3, -9, 0, 4, 1]


def plusminus(arr, num):
    pos = [x for x in arr if x > 0]
    neg = [x for x in arr if x < 0]
    zero = [x for x in arr if x == 0]
    print("{:.6f}".format(len(pos)/num))
    print("{:.6f}".format(len(neg)/num))
    print("{:.6f}".format(len(zero)/num))


plusminus(ar, 6)
