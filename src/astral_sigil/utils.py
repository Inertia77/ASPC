import math
import pygame


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))


def vec_from_keys(keys) -> pygame.Vector2:
    x = 0
    y = 0
    if keys[pygame.K_a]:
        x -= 1
    if keys[pygame.K_d]:
        x += 1
    if keys[pygame.K_w]:
        y -= 1
    if keys[pygame.K_s]:
        y += 1

    vec = pygame.Vector2(x, y)
    if vec.length_squared() > 0:
        vec = vec.normalize()
    return vec


def safe_normalize(vec: pygame.Vector2) -> pygame.Vector2:
    if vec.length_squared() == 0:
        return pygame.Vector2(0, 0)
    return vec.normalize()


def draw_pixel_text(surface, font, text, pos, color=(230, 230, 230)):
    image = font.render(text, False, color)
    surface.blit(image, pos)


def approach(current: float, target: float, delta: float) -> float:
    if current < target:
        return min(current + delta, target)
    return max(current - delta, target)
