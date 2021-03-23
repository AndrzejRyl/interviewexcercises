def solution(weights):
    sorted_weights = sorted(weights)

    result = []

    for index, weight in enumerate(sorted_weights):
        if weight != -1:
            i = len(sorted_weights) - 1
            current_cargo = [weight]
            # You can change this to binary search with element removal to have nlogn
            while i > index:
                if sorted_weights[i] != -1 and weight + sorted_weights[i] <= 10:
                    current_cargo += [sorted_weights[i]]
                    sorted_weights[i] = -1
                    break
                i -= 1
            result.append(current_cargo)

    return result
