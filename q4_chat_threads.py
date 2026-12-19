import sys

def findTime(conversation, infected):
    INF = float("inf")
    n = len(conversation)
    # Process right to left. d[i] = second in which thread i is terminated.
    # stack holds "visible" right neighbours (nearest on top) with strictly
    # increasing death time towards the bottom.
    stack_idx = []   # indices
    stack_d = []     # death times
    last_inf = []    # position in stack of topmost infected entry at/below
    ans = 0
    for i in range(n - 1, -1, -1):
        if stack_idx:
            k = last_inf[-1]
            if k == -1:
                d = INF
            else:
                # death time = death time of the entry just above it + 1
                d = (stack_d[k + 1] + 1) if k + 1 < len(stack_d) else 1
        else:
            d = INF
        if d != INF:
            ans = max(ans, d)
        while stack_d and stack_d[-1] <= d:
            stack_idx.pop(); stack_d.pop(); last_inf.pop()
        prev = last_inf[-1] if last_inf else -1
        stack_idx.append(i); stack_d.append(d)
        last_inf.append(len(stack_idx) - 1 if conversation[i] == infected else prev)
    return ans

def main():
    data = sys.stdin.read().split()
    print(findTime(data[0], data[1]))

if __name__ == "__main__":
    main()
