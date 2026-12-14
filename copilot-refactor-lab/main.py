def bubble_sort(items):
    """Return a new list containing the items sorted in ascending order.

    Args:
        items: An iterable of mutually comparable values.

    Returns:
        A new list containing the sorted values. The input is not modified.
    """
    result = list(items)

    for end in range(len(result) - 1, 0, -1):
        swapped = False

        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True

        if not swapped:
            break

    return result


def sum_of_squares(numbers):
    """Return the sum of the squares of the given numbers.

    Args:
        numbers: An iterable of numeric values.

    Returns:
        The sum of each value multiplied by itself.
    """
    return sum(number * number for number in numbers)