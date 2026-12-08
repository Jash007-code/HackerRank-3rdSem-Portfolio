import sys


def main():
    read = sys.stdin.buffer.readline
    n, query_count = map(int, read().split())
    sequences = [[] for _ in range(n)]
    last_answer = 0

    for _ in range(query_count):
        query_type, x, y = map(int, read().split())
        sequence = sequences[(x ^ last_answer) % n]

        if query_type == 1:
            sequence.append(y)
        else:
            last_answer = sequence[y % len(sequence)]
            print(last_answer)


if __name__ == "__main__":
    main()
