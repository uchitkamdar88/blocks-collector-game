import pygame
import random
from settings import *

class Item:
    def __init__(self):
        self.rect = pygame.Rect(
            random.randint(0, WIDTH - ITEM_SIZE),
            0,
            ITEM_SIZE,
            ITEM_SIZE
        )

    def update(self):
        self.rect.y += ITEM_SPEED

    def draw(self, screen):
        pygame.draw.rect(screen, GREEN, self.rect)


class Bomb:
    def __init__(self):
        self.rect = pygame.Rect(
            random.randint(0, WIDTH - BOMB_SIZE),
            0,
            BOMB_SIZE,
            BOMB_SIZE
        )

    def update(self):
        self.rect.y += BOMB_SPEED

    def draw(self, screen):
        pygame.draw.rect(screen, RED, self.rect)