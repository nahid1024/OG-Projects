
arr = [3, 2, 1, 3]


def birthday_cake(arr):

    max_num = max(arr)

    candle_list = [x for x in arr if x == max_num]
    print(len(candle_list))


birthday_cake(arr)
