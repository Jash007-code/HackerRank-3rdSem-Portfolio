import sys


def main():
    scores = list(map(int, sys.stdin.buffer.read().split()))
    alice = scores[:3]
    bob = scores[3:6]
    alice_score = 0
    bob_score = 0

    for alice_value, bob_value in zip(alice, bob):
        if alice_value > bob_value:
            alice_score += 1
        elif alice_value < bob_value:
            bob_score += 1

    print(alice_score, bob_score)


if __name__ == "__main__":
    main()
