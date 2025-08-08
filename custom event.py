import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
BG_COLOR = (30, 30, 30)
FPS = 60

RED = (255, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Two Sprites Without Classes")
clock = pygame.time.Clock()

SPRITE_SIZE = 50

p1_pos = [200, 300]
p1_color = RED
p1_keys = {
    'up': pygame.K_UP,
    'down': pygame.K_DOWN,
    'left': pygame.K_LEFT,
    'right': pygame.K_RIGHT
}


p2_pos = [600, 300]
p2_color = BLUE
p2_keys = {
    'up': pygame.K_w,
    'down': pygame.K_s,
    'left': pygame.K_a,
    'right': pygame.K_d
}

speed = 5


def update_player(pos, keys_map, original_color):
    keys = pygame.key.get_pressed()
    dx, dy = 0, 0

    if keys[keys_map['up']]:
        dy = -speed
    if keys[keys_map['down']]:
        dy = speed
    if keys[keys_map['left']]:
        dx = -speed
    if keys[keys_map['right']]:
        dx = speed

    pos[0] += dx
    pos[1] += dy

    if (pos[0] < 0 or pos[0] + SPRITE_SIZE > WIDTH or
        pos[1] < 0 or pos[1] + SPRITE_SIZE > HEIGHT):
        return YELLOW
    else:
        return original_color

running = True
while running:
    clock.tick(FPS)
    screen.fill(BG_COLOR)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


    p1_color = update_player(p1_pos, p1_keys, RED)
    p2_color = update_player(p2_pos, p2_keys, BLUE)

    pygame.draw.rect(screen, p1_color, (*p1_pos, SPRITE_SIZE, SPRITE_SIZE))
    pygame.draw.rect(screen, p2_color, (*p2_pos, SPRITE_SIZE, SPRITE_SIZE))

    pygame.display.flip()

pygame.quit()
sys.exit()