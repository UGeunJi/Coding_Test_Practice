def solution(message, spoiler_ranges):
    answer = 0
    num = []
    
    message_li = list((message.split()))
    
    tmp = []

    for i in range(len(message)):
        if i == len(message) - 1:
            num.append(tmp)
        elif message[i] != ' ':
            tmp.append(i)
        elif message[i] == ' ':
            num.append(tmp)
            tmp = []
        
    important_message = []
    for j in range(len(spoiler_ranges)):
        for k in range(spoiler_ranges[j][0], spoiler_ranges[j][1] + 1):
            for x in range(len(num)):
                if k in num[x] and message_li[x] != 'x':
                    important_message.append(message_li[x])
                    message_li[x] = 'x'

    final_li = []
    for y in range(len(important_message)):
        if important_message[y] not in message_li and important_message[y] not in final_li:
            answer += 1
            final_li.append(important_message[y])

    return answer
