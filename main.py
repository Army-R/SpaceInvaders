import pygame
import random
import math
from pygame import mixer

# initialize pygame
pygame.init()

# Create the screen: w,h 
screen = pygame.display.set_mode((800, 600)) 

# Background image
background = pygame.image.load('images\\background.png')

# Background sound
mixer.music.load('sound\\background.wav')
mixer.music.play(-1) # -1 to play on loop

# Caption and Icon
pygame.display.set_caption('Space Invaders')
icon = pygame.image.load('images\\ovni.png')
pygame.display.set_icon(icon)

# Set Player image and coordinates 
playerImg = pygame.image.load('images\\player.png')
playerX = 370
playerY = 520
playerX_move = 0

# Enemies list for image and coordinates
enemyImg = [] 
enemyX = []
enemyY = []
enemyX_move = []
enemyY_move = []
num_of_enemies = 10

# Function to create the enemy
for _ in range(num_of_enemies):
    enemyImg.append(pygame.image.load('images\\enemy.png'))
    enemyX.append(random.randint(0, 735))
    enemyY.append(random.randint(50, 150))
    enemyX_move.append(0.2)
    enemyY_move.append(40)

# Set Bullet image and coordinates 
bulletImg = pygame.image.load('images\\bullet.png')
bulletX = 0
bulletY = 520
bulletY_move = 1
bullet_state = 'ready' # is not visible, no motion

# Set score text
score = 0
font = pygame.font.Font('freesansbold.ttf', 32)
fontX = 10
fontY = 10

# Game over text
game_over_text = pygame.font.Font('freesansbold.ttf', 72)

# Function to display scroe on the screen
def show_score(x, y):
    score_render = font.render('Score: ' + str(score), True, (0, 0, 0))
    screen.blit(score_render, (x, y))

# Function to display game over on the screen
def game_over():
    game_over_render = game_over_text.render('GAME OVER', True, (0, 0, 0))
    screen.blit(game_over_render, (200, 250))

# Function to display the player
def player(x, y):
    screen.blit(playerImg, (x, y))

# Function to display the enemy
def enemy(x, y, i):
    screen.blit(enemyImg[i], (x, y))

# Function to display and fire the bullet
def fire_bullet(x, y):
    global bullet_state
    bullet_state = 'fire' # is visible, in motion
    screen.blit(bulletImg, (x + 19, y + 10)) # add values to center the bullet

# Function to find the distance between two points with coordinates for the collition
def is_collition(enemyX, enemyY, bulletX, bulletY):
    distance = math.sqrt((math.pow(enemyX - bulletX, 2)) + (math.pow(enemyY - bulletY, 2)))
    if distance < 27:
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
                    # Bullet sound
                    bullet_sound = mixer.Sound('sound\\laser.wav')
                    bullet_sound.play()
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
    
    # Create a for loop to interate over the enemie list
    for i in range(num_of_enemies):
        # Game over
        if enemyY[i] > 500:
            for j in range(num_of_enemies):
                enemyY[j] = 2000
            game_over() # Call game over function
            break
        # Update enemyX values
        enemyX[i] += enemyX_move[i]
        # Make the enemy move left-right and down envery time it reach the boundary
        if enemyX[i] <= 0:
            enemyX_move[i] = 0.2
            enemyY[i] += enemyY_move[i]
        elif enemyX[i] >= 736:
            enemyX_move[i] = -0.2
            enemyY[i] += enemyY_move[i]
        
        # Call the collition function to check collition
        collition = is_collition(enemyX[i], enemyY[i], bulletX, bulletY)
        if collition:
            # Collition sound
            collition_sound = mixer.Sound('sound\\explosion.wav')
            collition_sound.play()
            bulletY = 520
            bullet_state = 'ready'
            score += 1
            enemyX[i] = random.randint(0, 735)
            enemyY[i] = random.randint(50, 150)

        # Call the enemy function
        enemy(enemyX[i], enemyY[i], i)

    # Bullet reload
    if bulletY <= 0:
        bulletY = 520
        bullet_state = 'ready'
    # Bullet movement calling bullet function
    if bullet_state is 'fire':
        fire_bullet(bulletX, bulletY)
        bulletY -= bulletY_move

    # Call player function
    player(playerX, playerY)
    # Call show_score function
    show_score(fontX, fontY)
    # Update the screen
    pygame.display.update()