def solution(s):
    """
    :type s: str
    :rtype: int
    """
    if len(s) == 1:
        return 1

    max_length = 0

    for start_index, starting_letter in enumerate(s[:-1]):
        current_letters = set()
        current_letters.add(starting_letter)
        current_length = 1

        if max_length > len(s) - start_index:
            return max_length

        for end_letter in s[start_index + 1:]:
            if end_letter in current_letters:
                break
            else:
                current_length += 1
                current_letters.add(end_letter)

        max_length = max(max_length, current_length)

    return max_length
