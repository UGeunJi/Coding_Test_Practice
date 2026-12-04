t = int(input())

for i in range(t):
    n, s = map(int, input().split())
    p_s = 10 ** 7 + n
    if s == p_s:
        print('Yes')
    else:
        print('No')
