import time

def bubble_sort(nums):
    arr = nums[:]   # copy so we don't modify the original
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

"""
Your tasks:

1. Generate lists of random integers for different sizes, such as:
   n_values = [100, 200, 300, 400, 500]
   (You may choose your own values)

2. For each n:
       - Create a random list of n integers.
       - Use time.perf_counter() before and after calling bubble_sort().
       - Record how long bubble_sort() took.

3. Store all the recorded times in a list.

4. Import matplotlib.pyplot as plt.
   Plot n_values (x-axis) vs. times (y-axis).

5. Add axis labels and a title.
  save the plot to "bubble_sort_times.png" [plt.savefig("bubble_sort_times.png")] 

Goal:
You should see the curve grow VERY quickly because Bubble Sort is O(n^2)
"""