s = input()

# make cyclic string
s = s + s

max_sum = 0

for i in range(len(s)):

    current = ""
    current_sum = 0

    for j in range(i, len(s)):

        # stop if substring becomes bigger than original string
        if len(current) >= len(s) // 2:
            break

        # if duplicate found stop current substring
        if s[j] in current:
            break

        current += s[j]

        # character value
        value = ord(s[j]) - ord('a') + 1

        current_sum += value

        if current_sum > max_sum:
            max_sum = current_sum

print(max_sum)