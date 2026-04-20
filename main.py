import pygame
from queue import Queue


with open("grid.txt", "r") as f:
    n, m = map(int, f.readline().split())
    grid = ['#' * (m + 2)]
    for l in f.readlines():
        grid.append('#' + l.strip() + '#')
    grid.append('#' * (m + 2))

def bfs(g, start=(1, 2), end=(6, 9)):
    dist = [[-1] * len(g[0]) for _ in range(len(g))]
    visited = [[False] * len(g[0]) for _ in range(len(g))]
    parent = [[None, None] * len(g[0]) for _ in range(len(g))]
    sx, sy = start
    visited[sx][sy] = True
    dist[sx][sy] = 0

    queue = Queue()
    queue.put(start)

    while not queue.empty():
        vx, vy = queue.get()
        for dx, dy in [(0, 1), (1, 0), (-1, 0), (0, -1)]:
            ux = vx + dx
            uy = vy + dy
            if g[ux][uy] == '.' and not visited[ux][uy]:
                visited[ux][uy] = True
                parent[ux][uy] = (vx, vy)
                dist[ux][uy] = dist[vx][vy] + 1
                queue.put((ux, uy))

    return dist, parent


dist, parent = bfs(grid)
print(dist[6][9])


pygame.init()

screen = pygame.display.set_mode((500, 500), flags=pygame.RESIZABLE)
clock = pygame.time.Clock()
running = True

for row in grid:
    print(row)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen_size = screen.get_size()

    screen.fill((0, 0, 0))

    x = 0
    y = 0

    for row in grid[1:-1]:
        for char in row[1:-1]:
            if char == '#':
                pygame.draw.rect(screen, (0, 255, 0), (x, y, screen_size[0] // m, screen_size[1] // n))
            x += screen_size[0] // m
        x = 0
        y += screen_size[1] // n

    pygame.display.flip()

    clock.tick(60)

pygame.quit()
