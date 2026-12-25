import sys


def binary_search(nums: list[int], target: int) -> int | None:
    low, high = 0, len(nums)

    while low < high:
        mid = low + (high - low) // 2

        if nums[mid] == target:
            return mid
        elif target > nums[mid]:
            low = mid + 1
        else:
            high = mid

    return None


def main() -> int:
    if len(sys.argv) != 3:
        print(f'Usage: {sys.argv[0]} "1 2 3 4 5" <target>', file=sys.stderr)
        return 1

    try:
        nums = sorted(int(val) for val in sys.argv[1].split())
    except ValueError:
        print("Invalid array.")
        return 1

    try:
        target = int(sys.argv[2])
    except ValueError:
        print("Invalid target. (expected integer)")
        return 1

    position = binary_search(nums, target)

    if position is None:
        print("The target element was not found in the array.")
    else:
        print(f"The target element was found at index position: {position}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
