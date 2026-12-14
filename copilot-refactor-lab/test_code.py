import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("items", "expected"),
    [
        ([], []),
        ([1], [1]),
        ([3, 1, 2], [1, 2, 3]),
        ([5, -2, 0, 5, -2], [-2, -2, 0, 5, 5]),
        ([1, 2, 3, 4], [1, 2, 3, 4]),
        ([4, 3, 2, 1], [1, 2, 3, 4]),
        ((3, 1, 2), [1, 2, 3]),
    ],
)
def test_bubble_sort_returns_sorted_list(items, expected):
    assert bubble_sort(items) == expected


def test_bubble_sort_does_not_modify_input():
    items = [3, 1, 2]
    original = items.copy()

    result = bubble_sort(items)

    assert result == [1, 2, 3]
    assert items == original
    assert result is not items


def test_bubble_sort_accepts_generator():
    assert bubble_sort(value for value in [3, 1, 2]) == [1, 2, 3]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([], 0),
        ([1, 2, 3], 14),
        ([-2, 0, 3], 13),
        ([1.5, 2.0], 6.25),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected


def test_sum_of_squares_accepts_generator():
    assert sum_of_squares(value for value in [1, 2, 3]) == 14