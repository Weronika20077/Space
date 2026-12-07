
import pygame
from pygame.locals import *

pygame.init()

# Screen
screen_width = 600
screen_height = 800

screen = pygame.display.set_mode((screen_width, screen_height))
player_img = pygame.image.load("player.png").convert_alpha()
player_img = pygame.transform.scale(player_img, (50, 30))
pygame.display.set_caption("Space Invaders")

clock = pygame.time.Clock()

# Background
background = pygame.image.load("background.png")
background = pygame.transform.scale(background, (600, 800))
#display 

# BUNKER CLASS
class Bunker:
    def __init__(self, x, y):

        self.blocks = []
        self.block_size = 6

       
class Bunker:
    def __init__(self, x, y):

        self.block_size = 5
        self.blocks = []

        # 1 = block, 0 = empty space
        shape = [
            "00011111111000",
            "00111111111100",
            "01111111111110",
            "11111111111111",
            "11111111111111",
            "11111111111111",
            "11111100011111",
            "11111000001111",
            "11110000000111",
            "11100000000011"
        ]

        for row in range(len(shape)):
            for col in range(len(shape[row])):

                if shape[row][col] == "1":

                    block = pygame.Rect(
                        x + col * self.block_size,
                        y + row * self.block_size,
                        self.block_size,
                        self.block_size
                    )

                    self.blocks.append(block)

    def draw(self, screen):

        for block in self.blocks:
            pygame.draw.rect(screen, (225, 225, 0), block)

    def collision(self, bullet):

        for block in self.blocks[:]:

            if block.colliderect(bullet.rect):

                self.blocks.remove(block)
                return True

        return False
     

# BULLET CLASS
class Bullet:
    def __init__(self, x, y, speed, colour):

        self.rect = pygame.Rect(x, y, 5, 12)
        self.speed = speed
        self.colour = colour

    def update(self):
        self.rect.y += self.speed

    def draw(self, screen):
        pygame.draw.rect(screen, self.colour, self.rect)

# PLAYER CLASS
class Player:
    def __init__(self):

        self.rect = pygame.Rect(275, 720, 50, 30)
        self.speed = 5
        self.cooldown = 0

    def move(self, keys):

        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed

        if keys[pygame.K_RIGHT] and self.rect.right < screen_width:
            self.rect.x += self.speed

        if self.cooldown > 0:
            self.cooldown -= 1

    def shoot(self):

        if self.cooldown == 0:

            bullet = Bullet(
                self.rect.centerx - 2,
                self.rect.top,
                -7,
                (255, 255, 255)
            )

            player_bullets.append(bullet)

            self.cooldown = 20

    def draw(self, screen):
        screen.blit(player_img, self.rect)

# ENEMY CLASS
class Enemy:
    def __init__(self, x, y):

        self.rect = pygame.Rect(x, y, 35, 25)
        self.speed = 2

    def move(self):

        self.rect.x += self.speed

        if self.rect.right >= screen_width or self.rect.left <= 0:

            self.speed *= -1
            self.rect.y += 15

    def shoot(self):

        bullet = Bullet(
            self.rect.centerx - 2,
            self.rect.bottom,
            5,
            (255, 0, 0)
        )

        enemy_bullets.append(bullet)

    def draw(self, screen):
        pygame.draw.rect(screen, (255, 0, 0), self.rect)

# CREATE OBJECTS

player = Player()
lives = 3
respawn_timer = 0

enemies = [
    Enemy(100, 100),
    Enemy(200, 100),
    Enemy(300, 100),
    Enemy(400, 100),
    Enemy(150, 150),
    Enemy(250, 150),
    Enemy(350, 150)
]

# Four bunkers
bunkers = [
    Bunker(50, 600),
    Bunker(190, 600),
    Bunker(330, 600),
    Bunker(470, 600)
]

player_bullets = []
enemy_bullets = []

enemy_shoot_timer = 0

# GAME LOOP
run = True

while run:

    clock.tick(60)

    screen.blit(background, (0, 0))

    # EVENTS
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            run = False

    # PLAYER MOVEMENT
    keys = pygame.key.get_pressed()
    player.move(keys)

    if respawn_timer > 0:
        respawn_timer -= 1
    
    if keys[pygame.K_SPACE]:
        player.shoot()

    # ENEMY MOVEMENT
    for enemy in enemies:
        enemy.move()

    # ENEMY SHOOTING
    enemy_shoot_timer += 1

    if enemy_shoot_timer >= 90 and enemies:

        enemies[0].shoot()
        enemy_shoot_timer = 0

    # PLAYER BULLETS
    for bullet in player_bullets[:]:

        bullet.update()

        if bullet.rect.bottom < 0:
            player_bullets.remove(bullet)
            continue

        hit_bunker = False

        # Check bunker collision
        for bunker in bunkers:

            if bunker.collision(bullet):

                player_bullets.remove(bullet)
                hit_bunker = True
                break

        if hit_bunker:
            continue

        # Check enemy collision
        for enemy in enemies[:]:

            if bullet.rect.colliderect(enemy.rect):

                enemies.remove(enemy)
                player_bullets.remove(bullet)
                break

    # ENEMY BULLETS
    for bullet in enemy_bullets[:]:

        bullet.update()

        if bullet.rect.top > screen_height:
            enemy_bullets.remove(bullet)
            continue

        hit_bunker = False

        # Check bunker collision
        for bunker in bunkers:

            if bunker.collision(bullet):

                enemy_bullets.remove(bullet)
                hit_bunker = True
                break

        if hit_bunker:
            continue

        # Check player collision
        if bullet.rect.colliderect(player.rect) and respawn_timer == 0:

            enemy_bullets.remove(bullet)
            lives -= 1
            player.rect.x = 275
            respawn_timer = 90

            if lives <= 0:
                run = False

    # DRAW BUNKERS
    for bunker in bunkers:
        bunker.draw(screen)

    # DRAW PLAYER
    player.draw(screen)

    # DRAW ENEMIES
    for enemy in enemies:
        enemy.draw(screen)

    # DRAW PLAYER BULLETS
    for bullet in player_bullets:
        bullet.draw(screen)

    # DRAW ENEMY BULLETS
    for bullet in enemy_bullets:
        bullet.draw(screen)

    lives_text = pygame.font.Font(None, 32).render(
        f"Lives: {lives}", True, (255, 255, 255)
    )
    screen.blit(lives_text, (10, 10))

    pygame.display.update()

pygame.quit()


