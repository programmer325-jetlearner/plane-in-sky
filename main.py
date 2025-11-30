import pygame

pygame.init()

WIDTH=700
HEIGHT=500
TITLE="Airplane tester"
FPS=60
BG=pygame.image.load("bg.jpg")
BG=pygame.transform.scale(BG,(WIDTH,HEIGHT))
screen=pygame.display.set_mode((WIDTH,HEIGHT))

img=pygame.image.load("plane.png")
img=pygame.transform.scale(img,(70,100))

#create player sprite
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image=img
        self.rect=self.image.get_rect()
        self.speed=5
    
    def update(self,pressed_keys):
        if pressed_keys[pygame.K_UP]:
            self.rect.y-=self.speed
        if pressed_keys[pygame.K_DOWN]:
            self.rect.y+=self.speed
        if pressed_keys[pygame.K_LEFT]:
            self.rect.x-=self.speed
        if pressed_keys[pygame.K_RIGHT]:
            self.rect.x+=self.speed
        
        #keep player on the screen
        self.rect.x=max(0,min(self.rect.x,WIDTH-self.rect.width))
        self.rect.y=max(0,min(self.rect.y,HEIGHT-self.rect.height))


clock=pygame.time.Clock()
def start_game():
    player=Player()
    sprites=pygame.sprite.Group()
    sprites.add(player)

    running=True
    while running:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                running=False
                pygame.quit()
                exit()
        pressed_keys=pygame.key.get_pressed()
        player.update(pressed_keys)
        screen.blit(BG,(0,0))
        sprites.draw(screen)

        pygame.display.flip()
        clock.tick(FPS)

start_game()
        