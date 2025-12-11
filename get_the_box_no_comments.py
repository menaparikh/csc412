# Name: Mena Parikh
# Class: CSC412
# Purpose: This program is a simple game where the player avoids boxes and tries to reach the goal.
# Date: 12/09/2025

#### Constants ####
WIDTH = 600
HEIGHT = 400
YELLOW = (255, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
BLACK = (0, 0, 0)

#### Setup ####
import pygame
import sys
pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Avoid the Boxes")

clock = pygame.time.Clock()

#### State Initialization ####
player_radius = 15
player_x, player_y = 50, HEIGHT // 2
player_speed = 20

box = pygame.Rect(200, 100, 40, 40)
goal = pygame.Rect(WIDTH - 60, HEIGHT // 2 - 20, 40, 40)

# Examples other Data Types to know
radius = 15 # integer
pi = 3.14159 # float or double
is_it_raining = False # boolean
my_name = "Mena" # string
my_stuff = [1, 2, 3, 4, 5] # list

#### Abstractions ####
#none for now

#### Game Loop ####
running = True
while running:
    ### Event Loop ###
    for event in pygame.event.get(): # a colon indicates the start of a block of code after it
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                # The user pressed the left arrow key
                player_x -= player_speed
            if event.key == pygame.K_RIGHT:
                # The user pressed the right arrow key
                player_x += player_speed

# Block of code: A collection of code that are indented the same amount or more as the code around it. 
# Keys: variables that show which keys are being pressed.

    ### Logic Phase ###
    # keys = pygame.key.get_pressed()
    # if keys[pygame.K_LEFT]:
    #     player_x -= player_speed #updated state
    # if keys[pygame.K_RIGHT]:
    #     player_x += player_speed
    # if keys[pygame.K_UP]:
    #     player_y -= player_speed
    # if keys[pygame.K_DOWN]:
    #     player_y += player_speed

# COMMAND SLASHES: Comments out multiple lines at once
    player_x = max(player_radius, min(WIDTH - player_radius, player_x))
    player_y = max(player_radius, min(HEIGHT - player_radius, player_y))

    player_rect = pygame.Rect(player_x - player_radius, player_y - player_radius,
                              player_radius * 2, player_radius * 2)
    
    if player_rect.colliderect(box):
        print("You hit the box! Game over.")
        running = False

    if player_rect.colliderect(goal):
        print("You win!")
        running = False

    ### Draw Phase ###
    screen.fill(BLACK)
    pygame.draw.circle(screen, YELLOW, (player_x, player_y), player_radius)
    pygame.draw.rect(screen, RED, box)
    pygame.draw.rect(screen, BLUE, goal)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()

# Major Game Components:
#### OUTSIDE THE GAME LOOP ####
# Constants: Variables that are used throughout the game.
# Setup: The code that sets up the game (like the screen, the clock, etc.)
# State Initialization: The code that initializes the game state (like the player's position, the boxes' positions, etc.)
# Abstractions: The code that is used to abstract the game (like the player's position, the boxes' positions, etc.)

# Game Loop: The main loop of the game that runs continuously. (While True)
### Event Loop: The loop that checks for events (like mouse clicks, keyboard presses, etc.) (For _____:) - followed by a block
### Logic Phase: The phase of the game that handles the game logic (like the player's movement, the boxes' movement, etc.)
### Draw Phase: The phase of the game that handles the drawing of the game (like the player's position, the boxes' positions, etc.)

# find example of pygame code online and find these

# event-based movement: the player moves based on the keys pressed
# logic-based movement: the player moves based on the logic of the game

# 4 Pillars of CS:
# State: The current state of the game (like the player's position, the boxes' positions, etc.) (Variables)
# Branching: Determines the path of the program based on the state of the game (Is this close enough to hit?) (if else statements)
# Iteration: Repeats a block of code a certain number of times (while loops)
# Abstraction: Breaks down a complex problem into smaller, more manageable parts (functions)