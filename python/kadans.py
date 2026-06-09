


arr = [3,5,-9,0,0,4,5,-3,8,-20,1,4,-9,7]

curr_sum = max_sum = arr[0]

for i in range(1, len(arr)):

    curr_sum = max(
        arr[i],
        curr_sum + arr[i]
    )

    max_sum = max(
        max_sum,
        curr_sum
    )

print(max_sum)