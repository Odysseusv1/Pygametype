import pygame
import math
import sys

# Initialize pygame
pygame.init()

# Set up display
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Circular Animation")

IMAGE_PATH = "key-removebg-preview.png" 
sprite = pygame.image.load(IMAGE_PATH).convert_alpha()
sprite_rect = sprite.get_rect()

# Animation parameters
center_x, center_y = WIDTH // 2, HEIGHT // 2
radius = 200
angle = 0
speed = 0.02  # radians per frame

clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Calculate new position
    x = center_x + radius * math.cos(angle)
    y = center_y + radius * math.sin(angle)
    sprite_rect.center = (int(x), int(y))

    # Draw
    screen.fill((30, 30, 30))
    screen.blit(sprite, sprite_rect)
    pygame.display.flip()

    # Update angle
    angle += speed

    clock.tick(60)  # 60 FPS