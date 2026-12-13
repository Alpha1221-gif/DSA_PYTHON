## -----|| \/ CODE \/ ||---- ##

def radix_sort(nums, max_val=None):
    if not nums:
        return []

    # Use user's max_val if given, otherwise find the max automatically
    max_num = max(nums) if max_val is None else max_val

    place = 1
    while max_num // place > 0:
        buckets = [[] for _ in range(10)]
        for num in nums:
            digit = (num // place) % 10
            buckets[digit].append(num)
        nums = [num for bucket in buckets for num in bucket]
        place *= 10

    return nums


# Example: prompt user for max (blank = auto-find)
numbers = [170, 45, 75, 90, 802, 24, 2, 66]
user_input = input("Enter max number (or press Enter to auto-find): ").strip()
custom_max = int(user_input) if user_input else None

print(radix_sort(numbers, custom_max))

# OUTPUT = [2, 24, 45, 66, 75, 90, 170, 802]
