import pygame

pygame.init()

WIDTH = 500
HEIGHT = 500
sc = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

x = 250
y = 250
radius = 25

speed = 20

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
    keys = pygame.key.get_pressed()
    
    if keys[pygame.K_UP]:
        if y - radius - speed >= 0:
            y -= speed

    if keys[pygame.K_DOWN]:
        if y + radius + speed <= HEIGHT:
            y += speed

    if keys[pygame.K_LEFT]:
        if x - radius - speed >= 0:
            x -= speed

    if keys[pygame.K_RIGHT]:
        if x + radius + speed <= WIDTH:
            x += speed

    sc.fill((255, 255, 255))
    pygame.draw.circle(sc, (0, 0, 255), (x, y), radius)
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()