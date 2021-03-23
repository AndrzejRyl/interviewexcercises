def solution(s):
    """
    :type s: str
    :rtype: str
    """
    if len(s) <= 1:
        return s

    max_length = 0
    result = ""
    for i in range(len(s)):
        for j in range(len(s) + 1, i + 1, -1):
            if max_length >= j - i + 1:
                break
            substring = s[i:j]
            if substring == substring[::-1]:
                if max_length < j - i + 1:
                    max_length = j - i + 1
                    result = substring
                break

    return result
