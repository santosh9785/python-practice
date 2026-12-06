
def binary_search(nums, target):

    low = 0
    high = len(nums) - 1

    while low <= high:

        mid = (low + high) // 2

        if nums[mid] == target:
            return mid

        elif nums[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return -1

nums = [10, 20, 30, 40, 50, 60, 70]
target = 50

result = binary_search(nums, target)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")