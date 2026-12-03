def solution(numbers):
    answer = [-1] * len(numbers)
    stack = []

    for i, v in enumerate(numbers):                   # i: index, v: value
        while stack and numbers[stack[-1]] < v:       # First In Last Out
            idx = stack.pop()
            answer[idx] = v                           # Out until no any smaller value
        stack.append(i)                               # to Next value

    return answer
