from dataclasses import dataclass
import pygame


@dataclass
class Hitbox:
    rect: pygame.Rect
    damage: int
    lifetime: float
    owner: str = "player"

    def update(self, dt: float) -> bool:
        self.lifetime -= dt
        return self.lifetime > 0

    def draw(self, surface: pygame.Surface):
        # 用半透明临时攻击框表现斩击范围
        attack_surface = pygame.Surface((self.rect.width, self.rect.height), pygame.SRCALPHA)
        attack_surface.fill((180, 240, 255, 70))
        surface.blit(attack_surface, self.rect.topleft)
