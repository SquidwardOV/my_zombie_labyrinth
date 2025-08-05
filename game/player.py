# game/player.py
import pygame
from game.settings import WIDTH, HEIGHT

class Player(pygame.sprite.Sprite):
    def __init__(self, pos):
        super().__init__()
        self.image = pygame.image.load("assets/sprites/player.png").convert_alpha()
        self.rect = self.image.get_rect(center=pos)
        self.speed = 5

    def handle_input(self):
        keys = pygame.key.get_pressed()
        dx = dy = 0
        if keys[pygame.K_w]:
            dy = -self.speed
        if keys[pygame.K_s]:
            dy =  self.speed
        if keys[pygame.K_a]:
            dx = -self.speed
        if keys[pygame.K_d]:
            dx =  self.speed
        self.move(dx, dy)

    def move(self, dx, dy):
        # простая проверка границ экрана (потом заменим на коллизии с картой)
        new_rect = self.rect.move(dx, dy)
        if 0 <= new_rect.left and new_rect.right <= WIDTH:
            self.rect.x += dx
        if 0 <= new_rect.top  and new_rect.bottom <= HEIGHT:
            self.rect.y += dy

    def update(self):
        self.handle_input()
