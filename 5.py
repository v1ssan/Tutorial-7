def fast_sort(nums):
    # Assume all numbers are non-negative and not too large
    max_val = max(nums)
    freq = [0] * (max_val + 1)

    # Count occurrences
    for n in nums:
        freq[n] += 1

    # Rebuild sorted list
    result = []
    for i in range(len(freq)):
        for _ in range(freq[i]):
            result.append(i)

    return result


"""
You are given the sorting function above.

Your task:
1. Run the function on different lists and verify that it produces a sorted list.
2. Then answer the question:

   What is the time complexity of this algorithm?
   (Think about each loop separately, and how they scale with n.)

You do NOT need to rewrite or modify the code, just run it and reason about the complexity.
"""

# here is an example use
values = [11, 3, 19, 7, 1, 15, 9, 5, 13, 17]
print(fast_sort(values))