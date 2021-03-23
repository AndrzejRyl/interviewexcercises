impact_factors = {'A': 1, 'C': 2, 'G': 3, 'T': 4}


def solution(S, P, Q):
    sequence_length = len(S)
    solution_matrix = [[0] * sequence_length for _ in range(sequence_length)]

    for index, nucleotide in enumerate(S):
        solution_matrix[index][index] = impact_factors[nucleotide]

    for index in range(len(S)):
        for nucleotide_index in range(index + 1, len(S)):
            solution_matrix[index][nucleotide_index] = min(impact_factors[S[nucleotide_index]],
                                                           solution_matrix[index][nucleotide_index - 1])

    result = []

    for index in range(len(P)):
        result.append(solution_matrix[P[index]][Q[index]])

    return result
