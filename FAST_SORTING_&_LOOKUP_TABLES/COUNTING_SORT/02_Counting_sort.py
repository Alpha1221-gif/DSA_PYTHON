 # ---- // --- CODE --- \\ ---- #

def counting_sort(arr, min_val=None, max_val=None):
    if not arr:
        return arr

    # Automatically find min and max from the list if not provided
    if min_val is None:
        min_val = min(arr)
    if max_val is None:
        max_val = max(arr)

    # 1. Create a count array sized for the range
    range_size = max_val - min_val + 1
    count = [0] * range_size

    # 2. Count occurrences
    for num in arr:
        if min_val <= num <= max_val:
            count[num - min_val] += 1
        else:
            raise ValueError(f"Number {num} is outside the given range [{min_val}, {max_val}]")

    # 3. Rebuild the sorted array
    sorted_arr = []
    for i in range(range_size):
        actual_num = i + min_val
        sorted_arr.extend([actual_num] * count[i])

    return sorted_arr


# --- Taking optional range input from the user ---
raw_input = input("Enter the numbers to sort (separated by spaces or commas): ")
numbers = [int(x) for x in raw_input.replace(",", " ").split()]

min_input = input("Enter minimum value (or press Enter to auto-detect): ").strip()
max_input = input("Enter maximum value (or press Enter to auto-detect): ").strip()

# Convert to int only if the user typed something; otherwise keep as None
min_val = int(min_input) if min_input else None
max_val = int(max_input) if max_input else None

# Sort and display result
sorted_numbers = counting_sort(numbers, min_val, max_val)
print("Sorted array:", sorted_numbers)
