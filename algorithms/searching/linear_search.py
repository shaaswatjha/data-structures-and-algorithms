import sys


def linear_search(nums: list[int], target: int) -> int | None:
    for idx, num in enumerate(nums):
        if num == target:
            return idx

    return None


def main() -> int:
    if len(sys.argv) != 3:
        print(f'Usage: {sys.argv[0]} "1 2 3 4 5" <target>', file=sys.stderr)
        return 1

    try:
        nums = [int(val) for val in sys.argv[1].split()]
    except ValueError:
        print("Invalid array.", file=sys.stderr)
        return 1

    try:
        target = int(sys.argv[2])
    except ValueError:
        print("Invalid target. (expected integer)", file=sys.stderr)
        return 1

    position = linear_search(nums, target)

    if position is None:
        print("The target element was not found in the array.")
    else:
        print(f"The target element was found at index position: {position}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
