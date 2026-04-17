import pygame
import os

SCREEN_WIDTH  = 600
SCREEN_HEIGHT = 400

BLACK      = (0,   0,   0)
WHITE      = (255, 255, 255)
GRAY       = (50,  50,  50)
LIGHT_GRAY = (100, 100, 100)
GREEN      = (0,   200, 0)
RED        = (200, 0,   0)
YELLOW     = (255, 215, 0)

pygame.init()
screen     = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock      = pygame.time.Clock()
font_large = pygame.font.SysFont("Arial", 28, bold=True)
font_small = pygame.font.SysFont("Arial", 16)

playlist      = ['audio/Oasis - Acquiesce.mp3', "audio/Oasis - Digsy's Dinner.mp3", "audio/Oasis - Don't Look Back In Anger.mp3", "audio/Oasis - Stand by Me.mp3", "audio/Oasis - Wonderwall (Remastered).mp3"]
current_index = 0
is_playing    = False
start_time    = 0

pygame.mixer.music.load(playlist[current_index])

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_p and not is_playing:
                pygame.mixer.music.play()
                start_time = pygame.time.get_ticks()
                is_playing = True
            elif event.key == pygame.K_s:
                pygame.mixer.music.stop()
                is_playing = False
            elif event.key in (pygame.K_n, pygame.K_b):
                current_index = (current_index + (1 if event.key == pygame.K_n else -1)) % len(playlist)
                pygame.mixer.music.load(playlist[current_index])
                if is_playing:
                    pygame.mixer.music.play()
                    start_time = pygame.time.get_ticks()
            elif event.key == pygame.K_q:
                running = False

        if event.type == pygame.USEREVENT and is_playing:
            current_index = (current_index + 1) % len(playlist)
            pygame.mixer.music.load(playlist[current_index])
            pygame.mixer.music.play()
            start_time = pygame.time.get_ticks()

    pygame.mixer.music.set_endevent(pygame.USEREVENT)

    screen.fill(BLACK)

    title = playlist[current_index].split('/')[1]
    screen.blit(font_large.render(title, True, YELLOW),
                font_large.render(title, True, YELLOW).get_rect(center=(SCREEN_WIDTH // 2, 60)))

    status = "▶ PLAYING" if is_playing else "■ STOPPED"
    screen.blit(font_small.render(status, True, GREEN if is_playing else RED),
                font_small.render(status, True, GREEN if is_playing else RED).get_rect(center=(SCREEN_WIDTH // 2, 110)))

    elapsed = (pygame.time.get_ticks() - start_time) if is_playing else 0
    seconds = elapsed // 1000
    screen.blit(font_small.render(f"Time: {seconds // 60:02}:{seconds % 60:02}", True, WHITE),
                font_small.render(f"Time: {seconds // 60:02}:{seconds % 60:02}", True, WHITE).get_rect(center=(SCREEN_WIDTH // 2, 140)))

    pygame.draw.rect(screen, GRAY,  (80, 165, 440, 12), border_radius=6)
    pygame.draw.rect(screen, GREEN, (80, 165, int(440 * min(elapsed / 180000, 1.0)), 12), border_radius=6)

    for i, track in enumerate(playlist):
        color = YELLOW if i == current_index else LIGHT_GRAY
        screen.blit(font_small.render(f"{'→ ' if i == current_index else '   '}{os.path.basename(track)}", True, color),
                    (80, 195 + i * 20))

    screen.blit(font_small.render("[P] Play  [S] Stop  [N] Next  [B] Back  [Q] Quit", True, LIGHT_GRAY),
                font_small.render("[P] Play  [S] Stop  [N] Next  [B] Back  [Q] Quit", True, LIGHT_GRAY).get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 20)))

    pygame.display.flip()
    clock.tick(60)