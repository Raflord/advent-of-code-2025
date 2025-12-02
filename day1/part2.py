dial = 50
count = 0

with open("input.txt") as f:
    for x in f:
        if x[0] == "R":
            n = int(x[1:])
            while n != 0:
                dial += 1
                if dial > 99:
                    dial = 0
                    count += 1
                n -= 1

        if x[0] == "L":
            n = int(x[1:])
            while n != 0:
                dial -= 1
                if dial == 0:
                    count += 1
                if dial < 0:
                    dial = 99
                n -= 1

print(count, dial)
