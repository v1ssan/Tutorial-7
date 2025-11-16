def bin_search(nums, target):
    low = 0
    high = len(nums) - 1

    while low <= high:
        mid = (low + high) // 2

        if nums[mid] == target:
            return True
        elif nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return False

"""
Exercise: Run and Evaluate

Below is a binary search function (already provided above).
For this exercise, you do NOT need to write any code — just run it
with a list of your choice and test a few different target values.

Your task:
1. Call bin_search() with the `values` list below and some targets.
2. Look carefully at the results and decide:
       - Does the function always return the correct answer?
       - If not, explain briefly why.

"""

values = [11, 3, 19, 7, 1, 15, 9, 5, 13, 17]

# for example, does this return the correct answer?
print(bin_search(values, 17))

# how about this one?
print(bin_search(values, 19))