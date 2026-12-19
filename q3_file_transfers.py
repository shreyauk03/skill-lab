import sys

def min_schedules(intervals):
    # Two intervals clash if c <= b + 1, i.e. half-open [a, b+2) overlap.
    # Minimum schedules = maximum number of simultaneously clashing intervals.
    events = []
    for a, b in intervals:
        events.append((a, 1))        # start
        events.append((b + 2, -1))   # end (processed before start at same time)
    events.sort()
    cur = best = 0
    for _, d in events:
        cur += d
        best = max(best, cur)
    return best

def main():
    data = sys.stdin.read().split()
    n, m = int(data[0]), int(data[1])
    vals = list(map(int, data[2:2 + n * m]))
    intervals = [(vals[i * 2], vals[i * 2 + 1]) for i in range(n)]
    print(min_schedules(intervals))

if __name__ == "__main__":
    main()
