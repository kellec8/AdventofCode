import pytest

def rotate90(x, y, direction="clockwise"):
    if direction == "clockwise":
        return -y, x
    else:
        return y, -x

def findSquares(filename):
    with open(filename, "r") as file:
        lines = file.read().splitlines()
        lineCount = len(lines)
        squareCount = 0

        for y in range(lineCount - 1):
            for x in range(lineCount - 1):

                #check first char is a #, if so check for other #s in the same row
                if(lines[x][y] != "#"):
                    continue

                #check other #s in the same row, then check for #s in the same column, then check for #s in the diagonal
                for p in range(x + 1, lineCount):
                    if p - x + y >= lineCount:
                        continue
                    if(lines[p][y] != "#"):
                        continue
                    if(lines[x][p - x + y] != "#"):
                        continue
                    if(lines[p][p - x + y] != "#"):
                        continue
                    squareCount += 1

        return squareCount

def findSquaresRot(filename):
    with open(filename, "r") as file:
        lines = file.read().splitlines()
        lineCount = len(lines)
        squareCount = 0

        file.seek(0)

        squareCount = 0

        squares = []

        for y in range(lineCount - 1):
            for x in range(lineCount - 1):

                #Find first # then find next #, apply rotations and check each for #
                if(lines[x][y] != "#"):
                    continue

                for i in range(x + y * lineCount + 1, (lineCount) ** 2):

                    p = i % lineCount
                    q = i // lineCount



                    dir = "clockwise"
                    if(p < x):
                        dir = "counterclockwise"

                    xdif = p - x
                    ydif = q - y

                    x1, y1 = rotate90(xdif, ydif, dir)
                    r = p + x1
                    s = q + y1

                    x2, y2 = rotate90(x1, y1, dir)
                    t = r + x2
                    u = s + y2

                    square = set([(x, y), (p, q), (r, s), (t, u)])

                    if(lines[p][q] != "#"):
                        continue

                    if(t >= lineCount or u >= lineCount):
                        continue
                    if(lines[t][u] != "#" or t < 0 or u < 0):
                        continue

                    if(r >= lineCount or s >= lineCount):
                        continue
                    if(lines[r][s] != "#" or r < 0 or s < 0):
                        continue



                    if square not in squares:
                        squares.append(square)

        print(squares)

        return len(squares)

def main():
    print(findSquaresRot("D:/Github Repo/AdventofCode/dayThree/validation.txt"))

if __name__ == "__main__":
    main()