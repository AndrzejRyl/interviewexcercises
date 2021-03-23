def solution(strs):
    """
    :type strs: List[str]
    :rtype: List[List[str]]
    """

    result = {}

    for element in strs:
        sorted_string = tuple(sorted(element))
        if sorted_string in result.keys():
            result[sorted_string].append(element)
        else:
            result[sorted_string] = [element]

    return [value for key, value in result.items()]
