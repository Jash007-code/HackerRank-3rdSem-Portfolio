import sys


def main():
    time = sys.stdin.buffer.readline().strip().decode()
    period = time[-2:]
    hour = int(time[:2])

    if period == "AM":
        hour = 0 if hour == 12 else hour
    elif hour != 12:
        hour += 12

    print(f"{hour:02d}{time[2:-2]}")


if __name__ == "__main__":
    main()
