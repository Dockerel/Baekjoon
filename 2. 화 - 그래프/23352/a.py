import sys
from collections import deque

input = sys.stdin.readline

n, m = list(map(int, input().split()))
l1 = [list(map(int, input().split())) for _ in range(n)]


dy = [1, -1, 0, 0]
dx = [0, 0, 1, -1]

ret = 0
max_dist = 0


def bfs(y, x):

    global ret, max_dist

    visited = [[0] * m for _ in range(n)]

    q = deque()
    q.append([y, x, 0])

    visited[y][x] = 1

    while q:
        curr_y, curr_x, curr_dist = q.popleft()
        for i in range(4):
            ny = dy[i] + curr_y
            nx = dx[i] + curr_x
            if (
                ny < 0
                or ny >= n
                or nx < 0
                or nx >= m
                or visited[ny][nx]
                or l1[ny][nx] == 0
            ):
                continue
            visited[ny][nx] = 1
            q.append([ny, nx, curr_dist + 1])
            if curr_dist + 1 == max_dist:
                ret = max(ret, l1[y][x] + l1[ny][nx])
            elif curr_dist + 1 > max_dist:
                max_dist = curr_dist + 1
                ret = l1[y][x] + l1[ny][nx]


for i in range(n):
    for j in range(m):
        if l1[i][j] == 0:
            continue
        bfs(i, j)

print(ret)
