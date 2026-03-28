import pygame
from pacman import Pacman
from ghost import Ghost
screen_width = 800
screen_height = 640
screen = pygame.display.set_mode((screen_width, screen_height))

clock = pygame.time.Clock()

pygame.display.set_caption("Pac Man")
pygame.init()

black = pygame.Color(0,0,0)
blue =  pygame.Color(0,0,255)
running = True
pacman = Pacman()
ghost = Ghost("red")
wall_list = [(64,32),(32,32)]
orbs_list = []
def draw_wall():
    for wall in wall_list:
        pygame.draw.rect(screen,blue,pygame.Rect(wall[0],wall[1],32,32))
def set_orbs():
    for x in range(0, 800, 32):
        for y in range(0,640,32):
            if not (x,y) in wall_list:
                orbs_list.append((x,y))
def draw_orbs():
    return
set_orbs()
print(orbs_list)
while running:
    screen.fill(black)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                pacman.direction = 'left'
            elif event.key == pygame.K_RIGHT:
                pacman.direction = 'right'
            elif event.key == pygame.K_DOWN:
                pacman.direction = 'down'
            elif event.key == pygame.K_UP:
                pacman.direction = 'up'


        # if event.type == pygame.KEYUP:
        #     pacman.direction = ""

    pacman.move()
    screen.blit(pacman.pacman_img, (pacman.body[0], pacman.body[1]))
    screen.blit(ghost.ghost_img, (ghost.body[0], ghost.body[1]))
    draw_wall()
    clock.tick(10)

    pygame.display.update()


pygame.quit()

