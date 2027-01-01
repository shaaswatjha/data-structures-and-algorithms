import sys


def merge(left: list[int], right: list[int]) -> list[int]:
    result = []

    i, j = 0, 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def merge_sort(nums: list[int]) -> list[int]:
    if len(nums) <= 1:
        return nums

    mid = len(nums) // 2

    left = merge_sort(nums[:mid])
    right = merge_sort(nums[mid:])

    return merge(left, right)


def main() -> int:
    if len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} "9 7 1 -1 2"')
        return 1

    try:
        nums = [int(val) for val in sys.argv[1].split()]
    except ValueError:
        print("Invalid array. Expected array of integers.")
        return 1

    sorted_nums = merge_sort(nums)
    print(f"Sorted array: {sorted_nums}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
