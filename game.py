import pygame
import random
import sys
from settings import *
from player import Player
from entities import Item, Bomb


class Game:
    def __init__(self):
        self.player = Player()
        self.items = []
        self.bombs = []
        self.score = 0
        self.state = "PLAYING"

        self.font = pygame.font.Font(None, 36)
        self.big_font = pygame.font.Font(None, 64)

        # Buttons
        self.play_again_button = pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 + 20, 200, 50)
        self.quit_button = pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 + 90, 200, 50)

    # ---------------- SPAWN ---------------- #
    def spawn_entities(self):
        if random.randint(0, 100) < ITEM_SPAWN_RATE:
            self.items.append(Item())

        if random.randint(0, 100) < BOMB_SPAWN_RATE:
            self.bombs.append(Bomb())

    # ---------------- UPDATE ---------------- #
    def update(self):
        if self.state != "PLAYING":
            return

        keys = pygame.key.get_pressed()
        self.player.move(keys)

        self.spawn_entities()

        for item in self.items:
            item.update()

        for bomb in self.bombs:
            bomb.update()

        self.check_collisions()

    # ---------------- COLLISION ---------------- #
    def check_collisions(self):
        for item in self.items[:]:
            if self.player.rect.colliderect(item.rect):
                self.items.remove(item)
                self.score += 1

        for bomb in self.bombs:
            if self.player.rect.colliderect(bomb.rect):
                self.state = "GAME_OVER"

    # ---------------- EVENTS ---------------- #
    def handle_game_over_events(self, event):
        if self.state != "GAME_OVER":
            return

        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()

            if self.play_again_button.collidepoint(mouse_pos):
                self.restart()

            elif self.quit_button.collidepoint(mouse_pos):
                pygame.quit()
                sys.exit()

    # ---------------- DRAW HELPERS ---------------- #
    def draw_button(self, screen, rect, base_color, text, hover):
        scale = 1.08 if hover else 1.0

        new_w = int(rect.width * scale)
        new_h = int(rect.height * scale)

        new_x = rect.centerx - new_w // 2
        new_y = rect.centery - new_h // 2

        animated_rect = pygame.Rect(new_x, new_y, new_w, new_h)

        # shadow effect
        shadow_rect = animated_rect.copy()
        shadow_rect.y += 3
        pygame.draw.rect(screen, (0, 0, 0), shadow_rect, border_radius=8)

        # button
        pygame.draw.rect(screen, base_color, animated_rect, border_radius=8)

        # text
        text_surface = self.font.render(text, True, BLACK)
        screen.blit(
            text_surface,
            (
                animated_rect.x + (animated_rect.width - text_surface.get_width()) // 2,
                animated_rect.y + (animated_rect.height - text_surface.get_height()) // 2,
            ),
        )

    # ---------------- DRAW ---------------- #
    def draw(self, screen):
        screen.fill(WHITE)

        if self.state == "PLAYING":
            self.player.draw(screen)

            for item in self.items:
                item.draw(screen)

            for bomb in self.bombs:
                bomb.draw(screen)

            score_text = self.font.render(f"Score: {self.score}", True, BLACK)
            screen.blit(score_text, (10, 10))

        elif self.state == "GAME_OVER":
            mouse_pos = pygame.mouse.get_pos()

            # Title
            title = self.big_font.render("Game Over", True, BLACK)
            screen.blit(title, (WIDTH // 2 - title.get_width() // 2, HEIGHT // 2 - 120))

            # Score
            score_text = self.font.render(f"Final Score: {self.score}", True, BLACK)
            screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, HEIGHT // 2 - 50))

            # Hover states
            play_hover = self.play_again_button.collidepoint(mouse_pos)
            quit_hover = self.quit_button.collidepoint(mouse_pos)

            # Colors
            play_color = (0, 200, 0) if play_hover else GREEN
            quit_color = (200, 0, 0) if quit_hover else RED

            # Buttons
            self.draw_button(screen, self.play_again_button, play_color, "Play Again", play_hover)
            self.draw_button(screen, self.quit_button, quit_color, "Quit", quit_hover)

    # ---------------- RESTART ---------------- #
    def restart(self):
        self.player = Player()
        self.items.clear()
        self.bombs.clear()
        self.score = 0
        self.state = "PLAYING"