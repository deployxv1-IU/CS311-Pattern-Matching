import itertools
import random
import unittest
from algorithms import (
    naive_exact, kmp_exact, naive_parameterized, kmp_parameterized,
    build_lps, previous_distances, build_parameterized_lps,
)


class TestMatching(unittest.TestCase):
    def check_exact(self, text, pattern, expected):
        self.assertEqual(naive_exact(text, pattern), expected)
        self.assertEqual(kmp_exact(text, pattern), expected)

    def check_parameterized(self, text, pattern, expected):
        self.assertEqual(naive_parameterized(text, pattern), expected)
        self.assertEqual(kmp_parameterized(text, pattern), expected)

    def test_presentation_example(self):
        self.check_exact('ABABAC', 'ABAC', [2])
        self.assertEqual(build_lps('ABAC'), [0, 0, 1, 0])

    def test_multiple_matches(self):
        self.check_exact('ABABCABABC', 'ABC', [2, 7])

    def test_overlaps(self):
        self.check_exact('AAAAA', 'AAA', [0, 1, 2])
        self.check_parameterized('XYXYX', 'ABAB', [0, 1])

    def test_renaming(self):
        self.check_exact('XYXY', 'ABAB', [])
        self.check_parameterized('XYXY', 'ABAB', [0])
        self.check_parameterized('XYYX', 'ABAB', [])
        self.check_parameterized('XX', 'AB', [])
        self.check_parameterized('XY', 'AA', [])

    def test_window_boundary(self):
        self.check_parameterized('AXYX', 'ABA', [1])
        self.assertEqual(previous_distances('ABAB'), [0, 0, 2, 2])
        self.assertEqual(build_parameterized_lps([0, 0, 2, 2]), [0, 1, 2, 3])

    def test_edge_cases(self):
        for check in (self.check_exact, self.check_parameterized):
            check('', '', [0])
            check('ABC', '', [0, 1, 2, 3])
            check('', 'A', [])
            check('AB', 'ABCD', [])
        self.check_exact('AAAAAA', 'AAAB', [])
        self.check_parameterized('ABC', 'Z', [0, 1, 2])

    def test_exhaustive_small_binary_strings(self):
        strings = [''.join(s) for n in range(6) for s in itertools.product('AB', repeat=n)]
        for text in strings:
            for pattern in strings:
                expected = [i for i in range(len(text) - len(pattern) + 1) if text.startswith(pattern, i)]
                self.check_exact(text, pattern, expected)
                self.assertEqual(kmp_parameterized(text, pattern), naive_parameterized(text, pattern))

    def test_random_cross_check(self):
        rng = random.Random(311)
        for _ in range(1000):
            text = ''.join(rng.choices('ABCDE', k=rng.randrange(50)))
            pattern = ''.join(rng.choices('XYZ', k=rng.randrange(12)))
            self.assertEqual(kmp_parameterized(text, pattern), naive_parameterized(text, pattern))
            pattern = ''.join(rng.choices('ABCDE', k=rng.randrange(12)))
            self.assertEqual(kmp_exact(text, pattern), naive_exact(text, pattern))


if __name__ == '__main__':
    unittest.main()
