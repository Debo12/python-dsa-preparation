"""HT: Item In Common — interview exercise.

Return True when two lists share at least one item.
"""


def item_in_common(list1, list2):
    """Return whether list1 and list2 contain at least one common item.

    Time complexity: O(n + m)
    Space complexity: O(n)
    """
    items_in_list1 = {}

    for item in list1:
        items_in_list1[item] = True

    for item in list2:
        if item in items_in_list1:
            return True

    return False


if __name__ == "__main__":
    list1 = [1, 3, 5]
    list2 = [2, 4, 5]

    print(item_in_common(list1, list2))  # Expected output: True
