import sys

def winner(s):
    # Alex wins if the string has at least one vowel, otherwise Chris wins.
    return "Alex" if any(c in "aeiou" for c in s) else "Chris"

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    for s in data[1:n + 1]:
        print(winner(s))

if __name__ == "__main__":
    main()
