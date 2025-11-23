import pygame
from sys import exit
pygame.init()

screen = pygame.display.set_mode((400,400))
pygame.display.set_caption("Image window")
screen.fill("Turquoise")

text_font = pygame.font.Font(None,50)
text_surface = text_font.render("mygame", False, "green")

bg_surf = pygame.transform.scale(pygame.image.load("background.png").convert(), (400,400))

next_surf = pygame.transform.scale(pygame.image.load("helllo penguin.png").convert(), (100,100))

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    screen.blit(bg_surf, (0,0))
    screen.blit(next_surf, (200,200))
    screen.blit(text_surface, (20,20))
    pygame.display.update()
