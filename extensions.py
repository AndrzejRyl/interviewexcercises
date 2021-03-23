def are_nested_lists_equal(first_list, second_list):
    if len(first_list) != len(second_list):
        return False

    for index, first_element in enumerate(first_list):
        found = False
        for second_element in second_list:
            if sorted(first_element) == sorted(second_element):
                found = True
                break
        if not found:
            return False
    return True
