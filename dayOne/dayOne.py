def main():
    with open("D:/Github Repo/AdventofCode/dayOne/dayOne.txt", "r") as file:
        read_data = file.read()

        arr = {}

        for line in read_data.split():
            if arr.get(line) != None:
                arr[line] += 1
            else:
                arr[line] = 1

        arr = sorted(arr.items(), reverse=True, key = lambda x: (x[1], x[0]))

        print(arr)

        print(int(arr.pop(0)[0]) * int(arr.pop(0)[0]) * int(arr.pop(0)[0]))

        print(int(arr.pop(-1)[0]) * int(arr.pop(-1)[0]) * int(arr.pop(-1)[0]))

if __name__ == "__main__":
    main()