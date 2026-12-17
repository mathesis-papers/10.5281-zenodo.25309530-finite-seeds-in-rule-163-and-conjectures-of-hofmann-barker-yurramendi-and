#!/usr/bin/env python3
from fractions import Fraction
from math import factorial


def numeral(digits, base):
    value = 0
    for digit in digits:
        value = base * value + digit
    return value


def verify(limit=300):
    bases = (2, 3, 10)
    values = {base: [] for base in bases}
    radius = 2 * limit + 2
    cells = [int(index == 0) for index in range(-radius, radius + 1)]
    left = -radius
    site_checks = 0
    for time in range(limit + 1):
        central = cells[-time - left:time - left + 1]
        expected = [1] if time == 0 else [1, 0, 0] + [1, 0] * (time - 1)
        assert central == expected, time
        if time > 0:
            assert all(cells[:-time - left]) and all(cells[time - left + 1:]), time
        site_checks += len(cells)
        for base in bases:
            values[base].append(numeral(central, base))
        cells = [(163 >> (4 * west + 2 * center + east)) & 1
                 for west, center, east in zip(cells, cells[1:], cells[2:])]
        left += 1

    for base, series in values.items():
        scale = base * base
        assert series[:3] == [1, scale, scale * scale + base]
        for time, value in enumerate(series):
            if time >= 1:
                assert value == scale**time + base * Fraction(scale**(time - 1) - 1, scale - 1)
            if time >= 2:
                assert value == scale * series[time - 1] + base
            previous = series[time - 1] if time >= 1 else 0
            earlier = series[time - 2] if time >= 2 else 0
            coefficient = value - (1 + scale) * previous + scale * earlier
            assert coefficient == {0: 1, 1: -1, 2: base}.get(time, 0)

    for time in range(1, limit + 1):
        power = 4**time
        value = values[2][time]
        even_term = Fraction(7 * 2**(2 * time) - 9 + 5 * (-1)**(2 * time), 6)
        smaller = Fraction(2 * (4**(time - 1) - 1), 3)
        larger = Fraction(2 * (power - 1), 3)
        assert value == Fraction(7 * power - 4, 6) == even_term
        assert value == 2 * larger - smaller == larger + 2**(2 * time - 1)
        assert value == Fraction(10 * 4**(time - 1) - 1, 3) + Fraction(power - 1, 3)
    for degree, value in enumerate(values[10]):
        expected = Fraction(99 * int(degree == 0) - 100 + 991 * 100**degree, 990 * factorial(degree))
        assert Fraction(value, factorial(degree)) == expected

    print(f'Rule 163: times 0–{limit}, {site_checks} cell states in the exact dependency windows.')
    print(f'Bases 2, 3 and 10: values, recurrences and ordinary series coefficients through degree {limit}.')
    print(f'Even subsequence and companion identities: indices 1–{limit}; decimal exponential series: degrees 0–{limit}.')


def verify_finite_seeds(width=9, limit=20):
    masks = range(1, 1 << width)
    states_checked = 0
    for background in (0, 1):
        for mask in masks:
            support = {position for position in range(width) if mask & (1 << position)}
            first, last = min(support), max(support)
            margin = 2 * limit + 3
            left = -margin
            row = [background ^ int(position in support)
                   for position in range(left, width + margin)]
            start = 1 - background
            anchor = last + start
            snapshots = []
            for time in range(limit + 1):
                states_checked += len(row)
                if time >= start:
                    elapsed = time - start
                    zeros = {left + index + elapsed for index, value in enumerate(row) if value == 0}
                    assert min(zeros) == first and max(zeros) == anchor + 2 * elapsed
                    if background == 1 and all((position - first) % 2 == 0 for position in support):
                        assert zeros == {position + 2 * step for position in support
                                         for step in range(elapsed + 1)}
                    snapshots.append(zeros)
                row = [(163 >> (4 * west + 2 * center + east)) & 1
                       for west, center, east in zip(row, row[1:], row[2:])]
                left += 1

            for elapsed, zeros in enumerate(snapshots):
                for coordinate in range(first, first + elapsed + 2):
                    assert (coordinate in zeros) == (coordinate in snapshots[-1])
            coordinate = first
            stable_end = first + len(snapshots)
            stable_zeros = snapshots[-1]
            while coordinate + 3 <= stable_end:
                assert coordinate in stable_zeros
                coordinate += 3 if coordinate + 1 in stable_zeros else 2
                assert coordinate - 1 not in stable_zeros
                assert coordinate in stable_zeros
    print(f'Finite seeds: {2 * len(masks)} initial rows, times 0–{limit}, {states_checked} cell states.')
    print('Checked extreme zeros, stabilization bounds, limiting blocks and same-parity zero sets.')


if __name__ == '__main__':
    verify()
    verify_finite_seeds()
