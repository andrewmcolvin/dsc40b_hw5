def mode(numbers):
    '''
    Efficiently finds the mode of a list of numbers.
    '''
    #TODO: Implement the mode function
    nums = {}
    count = 0
    answer = numbers[0]

    for num in numbers:
        if num in nums:
            nums[num] = nums[num] + 1
        else:
            nums[num] = 1

        if nums[num] > count:
            count = nums[num]
            answer = num

    return answer
