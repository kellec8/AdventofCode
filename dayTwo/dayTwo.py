def distToNext(c, s = "roygbv", start = 0):
    cur = start
    nxt = s.find(c)

    while True:
        if cur == nxt:
            new_char = yield 6
        else:
            new_char = yield ((nxt - cur) % 6)

        cur = nxt
        nxt = s.find(new_char)

def main():
    with open("D:/Github Repo/AdventofCode/dayTwo/dayTwo.txt", "r") as file:
        total = 0
        s = "roygbv"
        for char in file.read():
            x = 0
            if total == 0:
                dist = distToNext(char, s)
                x = next(dist)
            else:
                x = dist.send(char)

            total += x
        
        print(total)

        file.seek(0)

        total = 0

        counts = { }
        for char in s:
            counts[char] = file.read().count(char)
            file.seek(0)
        print(counts)

        cur = 0
        str = s
        total = 0
        for char in str:
            dist = {}
            for char in str:
                dist[char] = distToNext(char, s, cur)
                dist[char] = next(dist[char])

            print(dist)

            cur = max(dist, key=lambda x: dist[x])

            total += dist[cur]
            total += (counts[cur] - 1) * 6

            str = str.replace(cur, "")
            cur = s.find(cur)

        print(total)


if __name__ == "__main__":
    main()