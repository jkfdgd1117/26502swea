T = int(input())

for test_case in range(T):
    N = int(input())
    xys = []
    for _ in range(N):
        x, y = map(int, input().split())
        xys.append((x, y))
    answer = 0
    for i in range(N):
        x, y = xys[i] # 언패킹! 
        max_width = 0
        max_height = 0
        for j in range(N): # 조건 맞는 점 찾아서 넓이구하기
            testx, testy = xys[j]
            if y == testy:
                max_width = max(max_width, abs(x - testx))
            if x == testx:
                max_height = max(max_height, abs(y - testy))
        if answer <= (max_width * max_height):
            answer = max_width * max_height
    print(answer)