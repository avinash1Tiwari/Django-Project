
nums = [3,1,6,8,23,55,11,45]

first = second = float('-inf')

for num in nums:
    if first<num:
        second = first
        first = num
    elif first>num>second:
        second = num


print(second)