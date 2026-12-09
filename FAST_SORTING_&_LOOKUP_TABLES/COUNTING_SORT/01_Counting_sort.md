# 🐍 Counting Sort 🧮

Counting Sort is a **non-comparison-based** sorting algorithm. It works by counting the number of occurrences of each distinct element in the input array and using arithmetic to determine the exact positions of each element in the output array.

---

## 🐍 Python Implementation

This implementation handles both **positive and negative integers** and maintains **stability** (preserving the relative order of equal elements).

```python
# 🐍 Python 3 Implementation of Counting Sort
def counting_sort(arr: list[int]) -> list[int]:
    """
    Sorts a list of integers using the Counting Sort algorithm.
    Handles negative numbers and maintains sorting stability.
    """
    if not arr:
        return []

    # 1️⃣ Find the range of input elements
    min_val = min(arr)
    max_val = max(arr)
    range_of_elements = max_val - min_val + 1

    # 2️⃣ Initialize count array and output array
    count = [0] * range_of_elements
    output = [0] * len(arr)

    # 3️⃣ Store the count of each element (shifted by min_val to handle negatives)
    for num in arr:
        count[num - min_val] += 1

    # 4️⃣ Modify the count array so each element stores the sum of previous counts
    # This determines the actual position of each element in the output array
    for i in range(1, len(count)):
        count[i] += count[i - 1]

    # 5️⃣ Build the output array by iterating in reverse to maintain stability
    for num in reversed(arr):
        index = count[num - min_val] - 1
        output[index] = num
        count[num - min_val] -= 1

    return output


# 🚀 Example Usage
if __name__ == "__main__":
    sample_data = [4, 2, -2, 8, 3, 3, 1, -2]
    sorted_data = counting_sort(sample_data)
    print(f"Original: {sample_data}")
    print(f"Sorted:   {sorted_data}")
    # ✅ Output: [-2, -2, 1, 2, 3, 3, 4, 8]
```

---

## ⏱️ Time and Space Complexity

Let **n** be the number of elements in the input array, and **k** be the range of the input (`max_val - min_val + 1`).

| Metric | Complexity | Explanation |
| :--- | :--- | :--- |
| 🟢 **Best-Case Time** | $O(n + k)$ | Always iterates through the input array ($n$) and count array ($k$) regardless of initial order. |
| 🟡 **Average-Case Time** | $O(n + k)$ | Linear time performance when $k$ is proportional to or smaller than $n$. |
| 🔴 **Worst-Case Time** | $O(n + k)$ | Degrades only if the range $k$ is significantly larger than $n$ (e.g., sorting `[1, 100000000]`). |
| 💾 **Space Complexity** | $O(n + k)$ | Requires an auxiliary `count` array of size $k$ and an `output` array of size $n$. |
| ⚖️ **Stability** | **✅ Yes** | Iterating backward in the final step preserves the original order of duplicate elements. |

---

## 🌍 Real-World Applications

Counting Sort is strictly used when the range of potential values ($k$) is known and relatively small compared to the number of items ($n$).

* 🔗 **Subroutine in Radix Sort:**
  Used as the underlying stable sorting mechanism inside **Radix Sort** to sort large numbers or strings digit-by-digit (or character-by-character).
* 🖼️ **Image Processing (Histogram Equalization):**
  Pixel intensities in standard 8-bit grayscale or RGB images fall within a fixed, small range (`0` to `255`). Counting Sort rapidly computes pixel frequency histograms to adjust image contrast.
* 📊 **Sorting Standardized Scores & Demographics:**
  Ideal for sorting massive datasets where keys have tight bounds, such as exam scores (`0–100`), human ages (`0–120`), or customer satisfaction ratings (`1–5` ⭐).
* 🌐 **Network Packet & Log Scheduling:**
  Routers and operating systems use it to prioritize packets or tasks that carry a fixed set of priority flags (e.g., priority levels `0` through `7`).
* 🧬 **Bioinformatics (DNA Sequencing):**
  Used when sorting or counting short k-mers (substrings of DNA bases `A, C, G, T`) where the alphabet size is strictly bounded.

---
🚀 **Happy Coding!** Feel free to clone this repository and practice these methods.


## 📝 License

This project is open-source and available under the [MIT License](LICENSE).
