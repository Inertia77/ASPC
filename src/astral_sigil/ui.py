import pygame
from .config import CONFIG


def draw_bar(surface, x, y, width, height, value, max_value, fill_color, border_color=(230, 230, 230)):
    ratio = 0 if max_value <= 0 else max(0, min(1, value / max_value))
    border = pygame.Rect(x, y, width, height)
    fill = pygame.Rect(x + 2, y + 2, int((width - 4) * ratio), height - 4)
    pygame.draw.rect(surface, border_color, border, 2)
    pygame.draw.rect(surface, fill_color, fill)


def draw_hud(surface, font, player, elapsed, kills, character_data):
    name = character_data.get("display_name", "Unknown Sigil")
    title = character_data.get("title", "Unnamed Covenant")

    surface.blit(font.render(f"{name} / {title}", False, (240, 240, 250)), (18, 14))
    surface.blit(font.render(f"Time: {elapsed:05.1f} / {CONFIG.survival_time:.0f}", False, (220, 220, 230)), (18, 42))
    surface.blit(font.render(f"Kills: {kills}", False, (220, 220, 230)), (18, 68))

    draw_bar(surface, 18, 100, 180, 16, player.hp, player.max_hp, (240, 90, 110))
    surface.blit(font.render("HP", False, (240, 240, 250)), (208, 97))

    draw_bar(surface, 18, 124, 180, 16, player.energy, player.max_energy, (100, 200, 255))
    surface.blit(font.render("Sigil", False, (240, 240, 250)), (208, 121))

    controls = "WASD Move | J Attack | K Dash | ESC Quit"
    surface.blit(font.render(controls, False, (170, 170, 185)), (18, CONFIG.height - 28))


def draw_center_message(surface, font_big, font, title, lines):
    title_img = font_big.render(title, False, (245, 245, 255))
    surface.blit(title_img, title_img.get_rect(center=(CONFIG.width // 2, CONFIG.height // 2 - 58)))

    y = CONFIG.height // 2 - 18
    for line in lines:
        img = font.render(line, False, (230, 230, 240))
        surface.blit(img, img.get_rect(center=(CONFIG.width // 2, y)))
        y += 30
