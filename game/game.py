# game/game.py

import pygame
from game.settings import WIDTH, HEIGHT, FPS
from game.player import Player

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Zombie Labyrinth")
        self.clock = pygame.time.Clock()
        self.running = True
        self.player = Player(pos=(WIDTH // 2, HEIGHT // 2))
        self.all_sprites = pygame.sprite.Group(self.player)

    def run(self):
        """Главный цикл игры."""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        pygame.quit()

    def handle_events(self):
        """Обработка событий (закрытие окна и т.п.)."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def update(self):
        """Обновление логики игры."""
        self.all_sprites.update()

    def draw(self):
        self.all_sprites.draw(self.screen)
        self.screen.fill((30, 30, 30))
        pygame.display.flip()
