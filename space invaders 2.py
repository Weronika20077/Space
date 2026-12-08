
import pygame
import random

pygame.init()

# SCREEN
screen_width = 600
screen_height = 800

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Space Invaders")

clock = pygame.time.Clock()
font = pygame.font.Font(None, 32)

# IMAGES
player_img = pygame.image.load("player.png").convert_alpha()
player_img = pygame.transform.scale(player_img, (50, 30))

background = pygame.image.load("background.png").convert()
background = pygame.transform.scale(background, (600, 800))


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


# BUNKER CLASS
class Bunker: # it is the class to represent the bunker control in game
    def __init__(self, x, y):# it define the constructor that runs automatically whenever new bunker is created
                            # self for indivial bunker created as x for horizontal and y for vertical position 
        self.block_size = 5 # each bunker is 5 pixels wide and 5 pixels high
        self.blocks = [] # stores the value so it can be reused again through out the class

        # 1 = block, 0 = empty space
        shape = [
            "00011111111000",  # this is 2d pattern to creat bunker shape 
            "00111111111100",
            "01111111111110",   # 1 means block should be created and 0 is the emppty space 
            "11111111111111",    # i got 10 row so the loop will run 10 times 
            "11111111111111",    # the rows contain 14 character so the loop runs 14 times each row
            "11111111111111",
            "11111100011111",
            "11111000001111",
            "11110000000111",
            "11100000000011"
        ]

        for row in range(len(shape)): # for start the loop in row of the variable that are present in cureent row
            for col in range(len(shape[row])):# another loop in first loop to represent col (cloumn) the shape finds how many character are there in paticular row
                                              #
                if shape[row][col] == "1": # checks the condition and accesses character in pattern to see if its equal to 1

                    block = pygame.Rect(              # pygame.rect is used to make rectangle using values
                        x + col * self.block_size,     # horizontal position 
                        y + row * self.block_size,      #vertical postion 
                        self.block_size,    #width of the size 
                        self.block_size     # height of the size
                    )

                    self.blocks.append(block) #append adds rectangle to the list to contain all bunker blocks

    def draw(self, screen): # is to display it on game window 

        for block in self.blocks: # this loops through every block store in bunker list
            pygame.draw.rect(screen, (225, 225, 0), block) #the rectangle shape is being drawn to make yellow colour

    def collision(self, bullet): # it defines the collison function the bullets are being checked whenever it hits the bunker

        for block in self.blocks[:]: # it loops through all the blockes in the bunker and copyy list of it

            if block.colliderect(bullet.rect):# its pygame collision detection method  to check whether two rectangles overlap

                self.blocks.remove(block) # remove item from the list when hit it shows the bunker getting distroyed 
                return True #send a value back to the code that called the function and tells the main game loop that collision happened

        return False #if loop finish without finding collision the fuction returns false and it did not hit the bunker block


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


# ALIEN CLASS
class Alien(pygame.sprite.Sprite): # creates alien class

    def __init__(self, x, y, num): #initialises class with x, y and num values
        super().__init__()

        self.image = pygame.image.load(
            "ALIENS" + str(num) + ".png"
        ).convert_alpha() #creates the image for the alien, with the image depending on the number value 

        self.image = pygame.transform.scale(
            self.image, (35, 25) #scales the created alien images
        )

        self.rect = self.image.get_rect() #gets the dimensions for the alien image
        self.rect.center = [x, y] #creates a center for the alien to move based on at coordinates x, y


# CREATE ALIENS
Alien_Group = pygame.sprite.Group() #creates a group called Alien_Group

alien_direction = 1 #determines whether alien moves right or left
alien_speed = 2 #determines speed of alien movement


def Create():

    for num in range(1, 4): #loops through num values 1 to 3

        for i in range(8): #loops through 8 times

            alien = Alien( 
                40 + i * 70, #determines the x position of the alien based on the i value
                100 + (num - 1) * 55, #determines the y position of the alien based on the num value
                num #sets the image number
            )

            Alien_Group.add(alien) #adds the created alien to the alien group


# MOVE ALIENS AND CHECK BUNKER COLLISION
def Move_Aliens(): #creates a function to move the aliens

    global alien_direction, game_over #gets the global values alien direction and game over

    change_direction = False #determines whether the direction has changed

    for alien in Alien_Group: #loops through the alien group for each element

        if alien.rect.right >= screen_width or alien.rect.left <= 0: #if right dimension of alien image is more than screen width (the right)
            change_direction = True                                  #or if the left dimension of alien image is less than 0 (the left)
            break                                                    #the change direction value is set to true

    if change_direction:

        alien_direction *= -1 #if the direction changes, the direction value is multipied by -1

        for alien in Alien_Group: 
            alien.rect.y += 15 #for each element in the alien group, their y is increased by 15

    # MOVE ALL ALIENS
    for alien in Alien_Group:
        alien.rect.x += alien_speed * alien_direction

    # CHECK IF ALIENS TOUCH BUNKERS
    for alien in Alien_Group:

        for bunker in bunkers:

            for block in bunker.blocks:

                if alien.rect.colliderect(block):
                    game_over = True
                    return

    # CHECK IF ALIENS REACH THE PLAYER
    for alien in Alien_Group:

        if alien.rect.bottom >= player.rect.top:
            game_over = True
            return


# ALIEN SHOOTING
def Alien_Shoot():

    if Alien_Group.sprites():

        random_alien = random.choice(Alien_Group.sprites())

        bullet = Bullet(
            random_alien.rect.centerx,
            random_alien.rect.bottom,
            5,
            (255, 0, 0)
        )

        enemy_bullets.append(bullet)


# RESET GAME
def Reset_Game():

    global player, lives, respawn_timer
    global player_bullets, enemy_bullets
    global bunkers, alien_direction, game_over

    player = Player()

    lives = 3
    respawn_timer = 0

    player_bullets = []
    enemy_bullets = []

    bunkers = [
        Bunker(50, 600),
        Bunker(190, 600),
        Bunker(330, 600),
        Bunker(470, 600)
    ]

    Alien_Group.empty()

    alien_direction = 1

    Create()

    game_over = False


# CREATE OBJECTS
player = Player()

lives = 3
respawn_timer = 0 #respawn timer is off because of no death, the timer counts in frames

player_bullets = []
enemy_bullets = []

bunkers = [
    Bunker(50, 600),
    Bunker(190, 600),
    Bunker(330, 600),
    Bunker(470, 600)
]

Create()

game_over = False

# ALIEN SHOOTING TIMER
Alien_Shoot_Event = pygame.USEREVENT + 1
pygame.time.set_timer(Alien_Shoot_Event, 1000)


# GAME LOOP
run = True

while run:

    clock.tick(30)

    # EVENTS
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            run = False

        if event.type == Alien_Shoot_Event and not game_over:
            Alien_Shoot()

        # RESTART AND QUIT
        if event.type == pygame.KEYDOWN:

            if game_over:

                if event.key == pygame.K_r:
                    Reset_Game()

                elif event.key == pygame.K_ESCAPE:
                    run = False

    # GAME OVER SCREEN
    if game_over:

        screen.fill((0, 0, 0))

        game_over_font = pygame.font.Font(None, 75)
        restart_font = pygame.font.Font(None, 36)

        game_over_text = game_over_font.render(
            "GAME OVER", True, (255, 0, 0)
        )

        restart_text = restart_font.render(
            "Press R to Restart", True, (255, 255, 255)
        )

        quit_text = restart_font.render(
            "Press ESC to Quit", True, (255, 255, 255)
        )

        screen.blit(
            game_over_text,
            game_over_text.get_rect(center=(300, 320))
        )

        screen.blit(
            restart_text,
            restart_text.get_rect(center=(300, 420))
        )

        screen.blit(
            quit_text,
            quit_text.get_rect(center=(300, 470))
        )

        pygame.display.flip()

        continue

    # PLAYER MOVEMENT
    keys = pygame.key.get_pressed()

    player.move(keys)

    if respawn_timer > 0:
        respawn_timer -= 1 #making the respawn timer go down if above 0

    if keys[pygame.K_SPACE]:
        player.shoot()

    # ALIEN MOVEMENT
    Move_Aliens()

    # PLAYER BULLETS
    for bullet in player_bullets[:]:

        bullet.update()

        if bullet.rect.bottom < 0:
            player_bullets.remove(bullet)
            continue

        hit_bunker = False

        # BUNKER COLLISION
        for bunker in bunkers:

            if bunker.collision(bullet):
                player_bullets.remove(bullet)
                hit_bunker = True
                break

        if hit_bunker:
            continue

        # ALIEN COLLISION
        for alien in Alien_Group.sprites():

            if bullet.rect.colliderect(alien.rect): #detects when alien is hit

                alien.kill()
                player_bullets.remove(bullet) #removes the bullet from the screen as the alien is killed
                break

    # ENEMY BULLETS
    for bullet in enemy_bullets[:]:

        bullet.update()

        if bullet.rect.top > screen_height:
            enemy_bullets.remove(bullet)
            continue

        hit_bunker = False

        # BUNKER COLLISION
        for bunker in bunkers:

            if bunker.collision(bullet):
                enemy_bullets.remove(bullet)
                hit_bunker = True
                break

        if hit_bunker:
            continue

        # PLAYER COLLISION
        if bullet.rect.colliderect(player.rect) and respawn_timer == 0: #detecting when player is hit

            enemy_bullets.remove(bullet) #removing the bullet

            lives -= 1 #removing one of the lives from the player

            player.rect.x = 275 #respawning the player and putting them back in their starting position
            respawn_timer = 90

            if lives <= 0:
                game_over = True

    # CHECK IF ALL ALIENS ARE DESTROYED
    if len(Alien_Group) == 0:
        game_over = True

    # DRAW BACKGROUND
    screen.blit(background, (0, 0))

    # DRAW BUNKERS
    for bunker in bunkers:
        bunker.draw(screen)

    # DRAW PLAYER
    if respawn_timer == 0 or respawn_timer % 10 < 5:
        player.draw(screen)

    # DRAW ALIENS
    Alien_Group.draw(screen)

    # DRAW PLAYER BULLETS
    for bullet in player_bullets:
        bullet.draw(screen)

    # DRAW ENEMY BULLETS
    for bullet in enemy_bullets:
        bullet.draw(screen)

    # DRAW LIVES
    lives_text = font.render(
        f"Lives: {lives}", True, (255, 255, 255)
    )

    screen.blit(lives_text, (10, 10))

    pygame.display.flip()


pygame.quit()
