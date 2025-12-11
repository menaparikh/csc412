### Constants
WIDTH = 720
HEIGHT = 500
### Setup
import pygame, sys
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
### State Initialization
# Three pieces of state: red, green, and blue color values
red = 100
green = 150
blue = 200
### Game Loop
running = True
while running:
    ### Event Loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    ### Game Logic
    # (No logic needed - just using the state variables)
    ### Draw code
    screen.fill("black")
    # RGB doesn't "choose" between red, green, and blue - it MIXES them all together!
    # Each value (0-255) controls how much of that color to add:
    # - red = 100 means "add a little bit of red"
    # - green = 150 means "add a medium amount of green"  
    # - blue = 200 means "add a lot of blue"
    # The computer mixes all three together to make one final color!
    color = (red, green, blue)
    # Draw a rectangle using that mixed color
    pygame.draw.rect(screen, color, (200, 100, 150, 250))
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
sys.exit()