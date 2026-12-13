# 🐍 Radix Sort in Python 🔢

**Radix Sort** is a fast, non-comparative integer sorting algorithm that sorts data with integer keys by grouping keys by individual digits that share the same significant position and value. It processes numbers digit by digit—typically from the **Least Significant Digit (LSD)** to the **Most Significant Digit (MSD)**—using a stable subroutine like **Counting Sort** at each step.

---

## 💻 Python Implementation

Here is a clean implementation of LSD Radix Sort in Python using Counting Sort as its stable sub-routine:

```python
def counting_sort_for_radix(arr, exp):
    n = len(arr)
    output = [0] * n
    count = [0] * 10  # Base-10 digits (0 to 9)

    # 1. Count occurrences of each digit at the current place value (exp)
    for i in range(n):
        index = (arr[i] // exp) % 10
        count[index] += 1

    # 2. Update count[i] to store the actual position of this digit in output[]
    for i in range(1, 10):
        count[i] += count[i - 1]

    # 3. Build the output array from right to left to maintain stability
    i = n - 1
    while i >= 0:
        index = (arr[i] // exp) % 10
        output[count[index] - 1] = arr[i]
        count[index] -= 1
        i -= 1

    # 4. Copy the sorted elements back into the original array
    for i in range(n):
        arr[i] = output[i]


def radix_sort(arr):
    # Handle empty arrays
    if not arr:
        return arr

    # Find the maximum number to know the number of digits
    max_val = max(arr)

    # Apply counting sort for every digit place (1s, 10s, 100s, ...)
    exp = 1
    while max_val // exp > 0:
        counting_sort_for_radix(arr, exp)
        exp *= 10

    return arr
'''python

# 🚀 Example Usage
if __name__ == "__main__":
    sample_data = [170, 45, 75, 90, 802, 24, 2, 66]
    print("Original Array:", sample_data)
    sorted_data = radix_sort(sample_data)
    print("Sorted Array:  ", sorted_data)



---
🚀 **Happy Coding!** Feel free to clone this repository and practice these methods.


## 📝 License

This project is open-source and available under the [MIT License](LICENSE).
