import pygame
class Pacman:
    def __init__(self):
        self.body = [96,96]
        self.pacman_img = pygame.transform.scale(pygame.image.load("pacman.png"), (32, 32))
        self.direction = ""

    def move(self):
        if self.direction == 'left':
            self.body[0] = self.body[0] - 32
        if self.direction == 'right':
            self.body[0] = self.body[0] + 32
        if self.direction == 'up':
            self.body[1] = self.body[1] - 32
        if self.direction == 'down':
            self.body[1] = self.body[1] + 32