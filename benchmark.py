"""Small reproducible experiments inspired by the paper (not a replication)."""
import random
from statistics import mean
from time import perf_counter
from algorithms import naive_exact, kmp_exact, naive_parameterized, kmp_parameterized


def time_search(function, text, pattern):
    start = perf_counter()
    matches = function(text, pattern)
    return perf_counter() - start, matches


def compare(label, functions, cases):
    times = [[], []]
    for text, pattern in cases:
        t1, a = time_search(functions[0], text, pattern)
        t2, b = time_search(functions[1], text, pattern)
        if a != b:
            raise AssertionError("Algorithms disagree")
        times[0].append(t1)
        times[1].append(t2)
    naive, kmp = map(mean, times)
    ratio = naive / kmp if kmp else float('inf')
    print(f"{label:30} {naive * 1000:10.3f} {kmp * 1000:10.3f} {ratio:9.2f}")


def random_cases(rng, alphabet, n=20000, m=64, trials=5):
    cases = []
    for _ in range(trials):
        text = rng.choices(alphabet, k=n)
        pattern = ''.join(rng.choices(alphabet, k=m))
        # Plant five non-overlapping exact matches in disjoint regions.
        for block in range(5):
            start = rng.randrange(block * (n // 5), (block + 1) * (n // 5) - m + 1)
            text[start:start + m] = pattern
        cases.append((''.join(text), pattern))
    return cases


def main():
    rng = random.Random(311)
    exact = (naive_exact, kmp_exact)
    parameterized = (naive_parameterized, kmp_parameterized)
    print("Mean end-to-end times (ms), 5 trials per scenario")
    print("Ratio = Naive / KMP; >1 means KMP is faster")
    print(f"{'Scenario':30} {'Naive':>10} {'KMP':>10} {'Ratio':>9}")
    for alphabet in ('AB', 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'):
        cases = random_cases(rng, alphabet)
        compare(f"Random exact (k={len(alphabet)})", exact, cases)
        compare(f"Random parameterized (k={len(alphabet)})", parameterized, cases)
    compare("Structured exact", exact, [('A' * 20000, 'A' * 63 + 'B')] * 5)
    print("Timings vary by implementation, Python version, hardware and workload.")


if __name__ == '__main__':
    main()
