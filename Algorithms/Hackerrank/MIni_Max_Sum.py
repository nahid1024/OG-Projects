ar = [1, 2, 3, 4, 5]


def minmax(arr):
    store = []
    total = sum(arr)
    for n in range(len(arr)):
        get = arr[n]
        store.append(total-get)
    print(f"{min(store)} {max(store)}")


minmax(ar)
