import pygame
import random
import math

# initialize pygame
pygame.init()

# Create the screen: w,h 
screen = pygame.display.set_mode((800, 600)) 

# Background image
background = pygame.image.load('images\\background.png')

# Caption and Icon
pygame.display.set_caption('Space Invaders')
icon = pygame.image.load('images\\ovni.png')
pygame.display.set_icon(icon)

# Set Player image and coordinates 
playerImg = pygame.image.load('images\\player.png')
playerX = 370
playerY = 520
playerX_move = 0

# Set Enemy image and coordinates 
enemyImg = pygame.image.load('images\\enemy.png')
enemyX = random.randint(0, 735)
enemyY = random.randint(50, 150)
enemyX_move = 0.1
enemyY_move = 40

# Set Bullet image and coordinates 
bulletImg = pygame.image.load('images\\bullet.png')
bulletX = 0
bulletY = 520
bulletY_move = 1
bullet_state = 'ready' # is not visible, no motion

# Score variable
score = 0

# Function to display the player
def player(x, y):
    screen.blit(playerImg, (x, y))

# Function to display the enemy
def enemy(x, y):
    screen.blit(enemyImg, (x, y))

# Function to display and fire the bullet
def fire_bullet(x, y):
    global bullet_state
    bullet_state = 'fire' # is visible, in motion
    screen.blit(bulletImg, (x + 19, y + 10)) # add values to center the bullet

# Function to find the distance between two points with coordinates for the collition
def is_collition(enemyX, enemyY, bulletX, bulletY):
    distance = math.sqrt((math.pow(enemyX - bulletX, 2)) + (math.pow(enemyY - bulletY, 2)))
    if distance < 57:
        return True
    else:
        return False

# Game loop
running = True
while running:
    # RGB screen values
    screen.fill((255, 255, 255))
    # Set background
    screen.blit(background, (0, 0))
   
    for event in pygame.event.get():
        # Exit the screen
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            # Move the player to the left
            if event.key == pygame.K_LEFT:
                playerX_move = -0.3
            # Move the player to the right
            if event.key == pygame.K_RIGHT:
                playerX_move = 0.3
            # Shoot the bullet
            if event.key == pygame.K_SPACE:
                if bullet_state is 'ready':
                    bulletX = playerX # Get the current x coordinate of player
                    fire_bullet(bulletX, bulletY)
        
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                playerX_move = 0

    # Update playerX values
    playerX += playerX_move

    # Set boundaries for the player
    if playerX <= 0:
        playerX = 0
    elif playerX >= 736:
        playerX = 736

    # Update enemyX values
    enemyX += enemyX_move

    # Make the enemy move left-right and down envery time it reach the boundary
    if enemyX <= 0:
        enemyX_move = 0.1
        enemyY += enemyY_move
    elif enemyX >= 736:
        enemyX_move = -0.1
        enemyY += enemyY_move

    # Bullet reload
    if bulletY <= 0:
        bulletY = 520
        bullet_state = 'ready'
    # Bullet movement calling bullet function
    if bullet_state is 'fire':
        fire_bullet(bulletX, bulletY)
        bulletY -= bulletY_move

    # Call the collition function to check collition
    collition = is_collition(enemyY, enemyY, bulletX, bulletY)
    if collition:
        bulletY = 520
        bullet_state = 'ready'
        score += 1
        print(score)
        enemyX = random.randint(0, 735)
        enemyY = random.randint(50, 150)

    # Call player function
    player(playerX, playerY)
    # Call the enemy function
    enemy(enemyX, enemyY)

    # Update the screen
    pygame.display.update()