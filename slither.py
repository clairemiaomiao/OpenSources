import pygame
import random

# 初始化pygame
pygame.init()

# 游戏窗口大小
WIDTH, HEIGHT = 600, 400
CELL_SIZE = 20

# 颜色定义
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

# 创建游戏窗口
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("贪吃蛇")

# 设置时钟
clock = pygame.time.Clock()
FPS = 10  # 游戏速度

# 初始化贪吃蛇
snake = [(100, 100), (80, 100), (60, 100)]  # 初始蛇身
direction = 'RIGHT'

# 初始化食物
food = (random.randrange(0, WIDTH, CELL_SIZE), random.randrange(0, HEIGHT, CELL_SIZE))

# 游戏主循环
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != 'DOWN':
                direction = 'UP'
            elif event.key == pygame.K_DOWN and direction != 'UP':
                direction = 'DOWN'
            elif event.key == pygame.K_LEFT and direction != 'RIGHT':
                direction = 'LEFT'
            elif event.key == pygame.K_RIGHT and direction != 'LEFT':
                direction = 'RIGHT'

    # 移动蛇身
    head_x, head_y = snake[0]
    if direction == 'UP':
        head_y -= CELL_SIZE
    elif direction == 'DOWN':
        head_y += CELL_SIZE
    elif direction == 'LEFT':
        head_x -= CELL_SIZE
    elif direction == 'RIGHT':
        head_x += CELL_SIZE

    new_head = (head_x, head_y)
    snake.insert(0, new_head)

    # 检查是否吃到食物
    if new_head == food:
        food = (random.randrange(0, WIDTH, CELL_SIZE), random.randrange(0, HEIGHT, CELL_SIZE))
    else:
        snake.pop()  # 没吃到食物就移除尾部

    # 检查游戏结束条件
    if (
        head_x < 0 or head_x >= WIDTH or
        head_y < 0 or head_y >= HEIGHT or
        new_head in snake[1:]
    ):
        print("游戏结束！你的分数:", len(snake))
        running = False

    # 绘制游戏画面
    screen.fill(BLACK)
    for segment in snake:
        pygame.draw.rect(screen, GREEN, (*segment, CELL_SIZE, CELL_SIZE))
    pygame.draw.rect(screen, RED, (*food, CELL_SIZE, CELL_SIZE))
    pygame.display.update()

    clock.tick(FPS)

pygame.quit()
