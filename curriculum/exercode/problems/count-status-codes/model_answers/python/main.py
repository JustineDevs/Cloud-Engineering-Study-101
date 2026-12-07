import sys


def main():
    data = list(map(int, sys.stdin.read().split()))
    n = data[0]
    counts = {}
    for status in data[1:n + 1]:
        counts[status] = counts.get(status, 0) + 1
    for status in sorted(counts):
        print(status, counts[status])


if __name__ == "__main__":
    main()
