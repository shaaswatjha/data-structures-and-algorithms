import sys


def bubble_sort(nums: list[int]) -> None:
    n = len(nums)

    for i in range(n):
        swapped = False

        for j in range(n - i - 1):
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
                swapped = True

        if not swapped:
            break


def main() -> int:
    if len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} "1 2 3 4 5"', file=sys.stderr)
        return 1

    try:
        nums = [int(val) for val in sys.argv[1].split()]
    except ValueError:
        print("Invalid array. Expected an array of integers.", file=sys.stderr)
        return 1

    bubble_sort(nums)
    print(f"Sorted list: {nums}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
