def solution(A, B, K):
    top_bound_divisible = B % K == 0
    bottom_bound_divisible = A % K == 0

    base_result = int((B - A) / K)
    if top_bound_divisible or bottom_bound_divisible:
        base_result += 1
    return base_result
