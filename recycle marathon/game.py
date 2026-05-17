import pygame
from pygame.locals import *
import random
pygame.init()
screen=pygame.display.set_mode((1000,800))
bg=pygame.image.load("recycle marathon/background.png")

class Bin(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()#calling the init function of parent class
        self.image=pygame.image.load("recycle marathon/bin.png")
        self.image=pygame.transform.scale(self.image,(40,60))
        self.rect=self.image.get_rect()
allsprites=pygame.sprite.Group()
bin=Bin()
bin.rect.x=400
bin.rect.y=500
allsprites.add(bin)


while True:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            exit()
    screen.blit(bg,(0,0))
    allsprites.draw(screen)#draw all sprites on the screen
    pygame.display.update()
