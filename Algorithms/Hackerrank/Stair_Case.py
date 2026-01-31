def staircase(n, char):
    stair = ""
    character = char
    for i in range(1, n+1):
        if i == n:
            stair = stair + ((n-i)*" ")+(character*i)
        else:
            stair = stair + ((n-i)*" ")+(character*i)+"\n"

    print(stair)


while True:
    chars = input("Enter charcter(s): ")

    if chars == "quit":
        break
    else:
        max = int(input("Enter max limit: "))
        staircase(max, chars)


#print((" "*4)+"a")
# print((""+(5*" ")+("#"*1))+"\n"+((4*" ")+("#"*2)))
