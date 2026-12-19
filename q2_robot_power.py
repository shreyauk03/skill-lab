import sys

def equalize(power):
    # Optimal target is the median; cost = sum of |p - median|.
    p = sorted(power)
    med = p[len(p) // 2]
    return sum(abs(x - med) for x in p)

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    print(equalize(list(map(int, data[1:n + 1]))))

if __name__ == "__main__":
    main()
