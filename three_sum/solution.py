def solution(nums):
    """
    :type nums: List[int]
    :rtype: List[List[int]]
    """
    if len(nums) < 3:
        return []

    result = set()

    sorted_nums = sorted(nums)
    for i, first_element in enumerate(sorted_nums[:-2]):
        left = i + 1
        right = len(sorted_nums) - 1

        while left < right:
            current_sum = sorted_nums[i] + sorted_nums[left] + sorted_nums[right]

            if current_sum == 0:
                result.add((sorted_nums[i], sorted_nums[left], sorted_nums[right]))
                left = left + 1
                right = right - 1
            elif current_sum < 0:
                left = left + 1
            elif current_sum > 0:
                right = right - 1

    return [[element for element in item] for item in result]
