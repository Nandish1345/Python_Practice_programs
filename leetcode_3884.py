def firstMatchingIndex(s):
    n = len(s)

    for i in range(n):
        if s[i] == s[n - i - 1]:
            return i

    return -1


s = input("Enter a string: ")
print(firstMatchingIndex(s))