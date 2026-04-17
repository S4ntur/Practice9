import pygame
import sys
import datetime

SCREEN_WIDTH  = 600
SCREEN_HEIGHT = 600

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Mickey Mouse Clock")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 32, bold=True)
center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

background = pygame.transform.scale(pygame.image.load('images/clock.png').convert_alpha(), (SCREEN_WIDTH, SCREEN_HEIGHT))
body = pygame.transform.scale(pygame.image.load('images/mUmrP.png').convert_alpha(), (350, 350))
left_hand  = pygame.transform.scale(pygame.image.load('images/hand_left_centered.png').convert_alpha(), (300, 300))
right_hand = pygame.transform.scale(pygame.image.load('images/hand_right_centered.png').convert_alpha(), (300, 300))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    now    = datetime.datetime.now()
    minute_angle = -(now.minute / 60 * 360)
    second_angle = -(now.second / 60 * 360)

    rotated_left  = pygame.transform.rotate(left_hand,  second_angle)
    rotated_right = pygame.transform.rotate(right_hand, minute_angle)

    screen.blit(background, (0, 0))
    screen.blit(body, body.get_rect(center=center))
    screen.blit(rotated_left,  rotated_left.get_rect(center=center))
    screen.blit(rotated_right, rotated_right.get_rect(center=center))

    screen.blit(font.render(now.strftime("%M:%S"), True, (0, 0, 0)),
    font.render(now.strftime("%M:%S"), True, (0, 0, 0)).get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 30)))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()