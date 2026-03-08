import pygame
import sys
import random

pygame.init()

width, height = 800, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Shooting Game")
player_size = 50
player_x = width // 2 - player_size // 2
player_y = height - 2 * player_size
player_speed = 5
bullet_size = 5
bullet_speed = 10
bullets = []
enemy_size = 40
enemy_speed = 2
enemy_x = random.randint(0, width - enemy_size)
enemy_y = 0
score = 0
font = pygame.font.SysFont(None, 36)
white = (255,255,255)
red = (255,0,0)
black = (0,0,0)
clock = pygame.time.Clock()

# MAIN GAME LOOP
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # SHOOT
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            bullet_x = player_x + player_size // 2 - bullet_size // 2
            bullet_y = player_y
            bullets.append([bullet_x, bullet_y])

    # MOVEMENT
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < width - player_size:
        player_x += player_speed
    if keys[pygame.K_UP] and player_y > 0:
        player_y -= player_speed
    if keys[pygame.K_DOWN] and player_y < height - player_size:
        player_y += player_speed

    # BULLET MOVE
    for bullet in bullets:
        bullet[1] -= bullet_speed

    bullets = [bullet for bullet in bullets if bullet[1] > 0]

    # ENEMY MOVE
    enemy_y += enemy_speed
    if enemy_y > height:
        enemy_y = 0
        enemy_x = random.randint(0, width - enemy_size)

    # COLLISION
    for bullet in bullets:
        if (
            bullet[0] > enemy_x and
            bullet[0] < enemy_x + enemy_size and
            bullet[1] > enemy_y and
            bullet[1] < enemy_y + enemy_size
        ):
            bullets.remove(bullet)
            enemy_y = 0
            enemy_x = random.randint(0, width - enemy_size)
            score += 1

    # DRAW
    screen.fill(white)
    pygame.draw.rect(screen, red, (player_x, player_y, player_size, player_size))
    pygame.draw.rect(screen, black, (enemy_x, enemy_y, enemy_size, enemy_size))
    for bullet in bullets:
        pygame.draw.rect(screen, red, (bullet[0], bullet[1], bullet_size, bullet_size))
    score_text = font.render("Score: " + str(score), True, black)
    screen.blit(score_text, (10,10))
    pygame.display.flip()
    clock.tick(60)