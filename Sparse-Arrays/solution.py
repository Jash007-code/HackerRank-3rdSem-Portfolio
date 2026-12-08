from collections import Counter
import sys


def main():
    read = sys.stdin.buffer.readline
    string_count = int(read())
    frequencies = Counter(read().strip() for _ in range(string_count))
    query_count = int(read())

    for _ in range(query_count):
        query = read().strip()
        print(frequencies[query])


if __name__ == "__main__":
    main()
