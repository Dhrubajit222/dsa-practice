n = int(input())

arr = list(map(int, input().split()))

k = int(input())

possible = True

# checking transformation possible or not
for i in range(1, n):

    if (arr[i] - arr[0]) % k != 0:
        possible = False
        break

if possible == False:
    print(-1)

else:

    arr.sort()

    # take middle element
    target = arr[n // 2]

    operations = 0

    for num in arr:

        operations += abs(num - target) // k

    print(operations)