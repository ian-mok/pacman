import pygame
class Ghost:
    def __init__(self, color):
        self.body = [275,400]
        self.ghost_img =  pygame.transform.scale(pygame.image.load(f"{color}.png"), (32,32))
