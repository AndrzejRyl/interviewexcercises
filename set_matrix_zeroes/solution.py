def solution(matrix):
    """
    :type matrix: List[List[int]]
    :rtype: None Do not return anything, modify matrix in-place instead.
    """

    if len(matrix) == 0 or len(matrix[0]) == 0:
        return matrix

    columns = set()
    rows = set()

    for row_index, row in enumerate(matrix):
        for column_index, element in enumerate(row):
            if element == 0:
                rows.add(row_index)
                columns.add(column_index)

    for row_index in rows:
        matrix[row_index] = [0] * len(matrix[0])

    for column_index in columns:
        for row_index in range(len(matrix)):
            matrix[row_index][column_index] = 0

    return matrix
