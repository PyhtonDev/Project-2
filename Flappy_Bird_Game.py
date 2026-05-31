import pygame
import random
import sys
import math

pygame.init()

# Screen
WIDTH, HEIGHT = 500, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird - Stable Version")

clock = pygame.time.Clock()
FPS = 60

# Colors
SKY = (135, 206, 250)
WHITE = (255, 255, 255)
GREEN = (40, 180, 99)
DARK_GREEN = (20, 120, 60)
YELLOW = (255, 220, 40)
BLACK = (0, 0, 0)
RED = (255, 80, 80)

font = pygame.font.SysFont("arial", 32)
big_font = pygame.font.SysFont("arial", 60)

# Bird
bird_x = 120
bird_y = HEIGHT // 2
bird_vel = 0
gravity = 0.45
jump = -8.5
bird_radius = 18
flap_anim = 0

# Pipes
pipe_width = 80
pipe_gap = 170
pipe_speed = 4
pipes = []

pipe_timer = 0

# Game state
score = 0
game_state = "start"


# ---------------- FUNCTIONS ---------------- #

def create_pipe():
    h = random.randint(120, 420)
    top = pygame.Rect(WIDTH, 0, pipe_width, h)
    bottom = pygame.Rect(WIDTH, h + pipe_gap, pipe_width, HEIGHT)
    return top, bottom


def reset_game():
    global bird_y, bird_vel, pipes, score, game_state, pipe_timer
    bird_y = HEIGHT // 2
    bird_vel = 0
    pipes = []
    pipes.append(create_pipe())
    score = 0
    pipe_timer = 0
    game_state = "play"


def draw_bird():
    global flap_anim
    flap_anim += 0.25
    offset = math.sin(flap_anim) * 3

    pygame.draw.circle(screen, YELLOW, (bird_x, int(bird_y + offset)), bird_radius)
    pygame.draw.circle(screen, BLACK, (bird_x + 6, int(bird_y + offset) - 4), 3)


def draw_pipes():
    for top, bottom in pipes:
        pygame.draw.rect(screen, DARK_GREEN, top, border_radius=10)
        pygame.draw.rect(screen, GREEN, bottom, border_radius=10)


def check_collision(bird_rect):
    for top, bottom in pipes:
        if bird_rect.colliderect(top) or bird_rect.colliderect(bottom):
            return True
    return False


# ---------------- INIT ---------------- #
pipes.append(create_pipe())

running = True
while running:
    clock.tick(FPS)
    screen.fill(SKY)

    # EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if game_state == "start":
                    reset_game()

                elif game_state == "play":
                    bird_vel = jump

                elif game_state == "game_over":
                    reset_game()

    # ---------------- GAME LOGIC ---------------- #
    if game_state == "play":

        # Bird physics
        bird_vel += gravity
        bird_y += bird_vel

        bird_rect = pygame.Rect(
            bird_x - bird_radius,
            bird_y - bird_radius,
            bird_radius * 2,
            bird_radius * 2
        )

        # Pipe timer (SAFE METHOD)
        pipe_timer += 1
        if pipe_timer > 90:
            pipes.append(create_pipe())
            pipe_timer = 0

        # Move pipes
        for top, bottom in pipes:
            top.x -= pipe_speed
            bottom.x -= pipe_speed

        # Remove old pipes
        pipes = [p for p in pipes if p[0].x > -100]

        # Score
        for top, bottom in pipes:
            if top.x + pipe_width == bird_x:
                score += 1

        # Collisions
        if bird_y > HEIGHT or bird_y < 0:
            game_state = "game_over"

        if check_collision(bird_rect):
            game_state = "game_over"

    # ---------------- DRAW ---------------- #
    draw_pipes()
    draw_bird()

    # Score
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (20, 20))

    # ---------------- UI ---------------- #
    if game_state == "start":
        t = big_font.render("FLAPPY BIRD", True, BLACK)
        s = font.render("Press SPACE to Start", True, BLACK)
        screen.blit(t, (WIDTH//2 - t.get_width()//2, 200))
        screen.blit(s, (WIDTH//2 - s.get_width()//2, 300))

    if game_state == "game_over":
        t = big_font.render("GAME OVER", True, RED)
        s = font.render("Press SPACE to Restart", True, BLACK)
        screen.blit(t, (WIDTH//2 - t.get_width()//2, 200))
        screen.blit(s, (WIDTH//2 - s.get_width()//2, 300))

    pygame.display.update()

pygame.quit()
sys.exit()
