"""Educational implementations of exact and parameterized string matching.
All search functions return zero-based starting indices, including overlaps.
"""


def naive_exact(text, pattern):
    """Try each starting position and stop at the first mismatch."""
    if not pattern:
        return list(range(len(text) + 1))
    matches = []
    n, m = len(text), len(pattern)
    for start in range(n - m + 1):
        j = 0
        while j < m and text[start + j] == pattern[j]:
            j += 1
        if j == m:
            matches.append(start)
    return matches


def build_lps(pattern):
    """Longest proper prefix that is also a suffix for each prefix."""
    lps = [0] * len(pattern)
    j = 0
    for i in range(1, len(pattern)):
        while j > 0 and pattern[i] != pattern[j]:
            j = lps[j - 1]
        if pattern[i] == pattern[j]:
            j += 1
        lps[i] = j
    return lps


def kmp_exact(text, pattern):
    """Search with KMP failure links instead of restarting the text scan."""
    if not pattern:
        return list(range(len(text) + 1))
    lps = build_lps(pattern)
    matches = []
    j = 0  # State: number of matched pattern symbols.
    for i, char in enumerate(text):
        while j > 0 and char != pattern[j]:
            j = lps[j - 1]
        if char == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]  # Preserve overlapping matches.
    return matches


def naive_parameterized(text, pattern):
    """Try every window using a fresh, one-to-one symbol mapping."""
    if not pattern:
        return list(range(len(text) + 1))
    matches = []
    m = len(pattern)
    for start in range(len(text) - m + 1):
        forward, reverse = {}, {}
        for j, p in enumerate(pattern):
            t = text[start + j]
            if p in forward and forward[p] != t:
                break
            if t in reverse and reverse[t] != p:
                break
            forward[p] = t
            reverse[t] = p
        else:  # The loop finished without a mismatch.
            matches.append(start)
    return matches


def previous_distances(sequence):
    """0 for a first occurrence, otherwise distance to the previous one."""
    last = {}
    distances = []
    for i, symbol in enumerate(sequence):
        distances.append(i - last[symbol] if symbol in last else 0)
        last[symbol] = i
    return distances


def parameter_equal(pattern_distance, source_distance, matched):
    """Compare previous occurrences relative to the current window."""
    if pattern_distance == 0:
        # A previous occurrence outside the window is irrelevant.
        return source_distance == 0 or source_distance > matched
    return pattern_distance == source_distance


def build_parameterized_lps(distances):
    """Build failure links using parameterized equality, not literal equality."""
    lps = [0] * len(distances)
    j = 0
    for i in range(1, len(distances)):
        while j > 0 and not parameter_equal(distances[j], distances[i], j):
            j = lps[j - 1]
        if parameter_equal(distances[j], distances[i], j):
            j += 1
        lps[i] = j
    return lps


def kmp_parameterized(text, pattern):
    """KMP with previous-occurrence distances for consistent renaming."""
    if not pattern:
        return list(range(len(text) + 1))
    p = previous_distances(pattern)
    lps = build_parameterized_lps(p)
    matches = []
    j = 0
    # Precompute text distances for a simple educational implementation.
    for i, distance in enumerate(previous_distances(text)):
        while j > 0 and not parameter_equal(p[j], distance, j):
            j = lps[j - 1]
        if parameter_equal(p[j], distance, j):
            j += 1
        if j == len(p):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches
