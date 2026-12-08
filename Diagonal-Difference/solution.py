import sys


def main():
    read = sys.stdin.buffer.readline
    n = int(read())
    primary = 0
    secondary = 0

    for row_index in range(n):
        row = map(int, read().split())
        for column_index, value in enumerate(row):
            if row_index == column_index:
                primary += value
            if row_index + column_index == n - 1:
                secondary += value

    print(abs(primary - secondary))


if __name__ == "__main__":
    main()
