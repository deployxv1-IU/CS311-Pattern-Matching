"""Interactive demonstration: run python main.py in a terminal."""
from time import perf_counter
from algorithms import (
    naive_exact, kmp_exact, naive_parameterized, kmp_parameterized,
    build_lps, previous_distances,
)


def show_comparison(label, functions, text, pattern):
    print(f"\n{label}")
    results = []
    for function in functions:
        start = perf_counter()
        matches = function(text, pattern)
        elapsed = perf_counter() - start
        results.append(matches)
        print(f"{function.__name__:23} matches={matches}, time={elapsed:.6f} s")
    print("Same results:", results[0] == results[1])


def demo(text, pattern):
    print("\nText:", text)
    print("Pattern:", pattern)
    print("Exact LPS:", build_lps(pattern))
    print("Pattern previous distances:", previous_distances(pattern))
    show_comparison("Exact matching", (naive_exact, kmp_exact), text, pattern)
    show_comparison("Parameterized matching", (naive_parameterized, kmp_parameterized), text, pattern)


def main():
    print("CS311 - Pattern Matching: Naive vs KMP")
    print("1. Run built-in examples")
    print("2. Enter your own text and pattern")
    choice = input("Choose 1 or 2: ").strip()
    if choice == "1":
        demo("ABABAC", "ABAC")
        demo("XYXY", "ABAB")
        demo("AAAAA", "AAA")
    elif choice == "2":
        demo(input("Text: "), input("Pattern: "))
    else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()
