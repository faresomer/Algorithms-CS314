import heapq
from itertools import permutations


def optimal_merge(sizes, trace=False):
    """Greedy: always merge the two smallest files. Returns the minimum total cost."""
    heap = list(sizes)
    heapq.heapify(heap)
    total = 0
    step = 0

    while len(heap) > 1:
        x = heapq.heappop(heap)       # smallest
        y = heapq.heappop(heap)       # second smallest
        cost = x + y
        total += cost
        heapq.heappush(heap, cost)
        step += 1
        if trace:
            print(f"Step {step}: merge {x} + {y} = {cost:>2} | files left: {sorted(heap)}")

    return total


def balanced_merge_cost(a, b, c, d):
    """Merge (a+b) and (c+d) first, then merge the two results."""
    return (a + b) + (c + d) + (a + b + c + d)


def brute_force(sizes):
    """Check every possible merge order to prove the greedy answer is minimal."""
    best = float("inf")

    def solve(files, total):
        nonlocal best
        if len(files) == 1:
            best = min(best, total)
            return
        for i in range(len(files)):
            for j in range(i + 1, len(files)):
                merged = files[i] + files[j]
                rest = [f for k, f in enumerate(files) if k not in (i, j)]
                solve(rest + [merged], total + merged)

    solve(list(sizes), 0)
    return best


if __name__ == "__main__":
    reports = [3, 5, 7, 9]

    print("Greedy (two smallest each time):")
    answer = optimal_merge(reports, trace=True)
    print("Minimum total cost =", answer)

    print("\nBalanced merge (3+5) and (7+9):", balanced_merge_cost(*reports))
    print("Brute force over all orders:    ", brute_force(reports))