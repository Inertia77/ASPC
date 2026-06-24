import pygame

from .config import CONFIG
from .data_loader import load_character_data
from .entities import Player, spawn_enemy
from .utils import vec_from_keys
from .ui import draw_hud, draw_center_message


class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption(CONFIG.title)
        self.screen = pygame.display.set_mode((CONFIG.width, CONFIG.height))
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 26)
        self.font_big = pygame.font.Font(None, 54)

        self.character_data = load_character_data()
        self.reset()

    def reset(self):
        self.player = Player(
            pos=pygame.Vector2(CONFIG.width / 2, CONFIG.height / 2),
            character_data=self.character_data,
        )
        self.enemies = []
        self.hitboxes = []
        self.spawn_timer = 0
        self.elapsed = 0
        self.kills = 0
        self.state = "playing"

    def handle_events(self) -> bool:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return False

                if self.state != "playing" and event.key == pygame.K_r:
                    self.reset()

                if self.state == "playing":
                    if event.key == pygame.K_j:
                        hitbox = self.player.try_attack()
                        if hitbox:
                            self.hitboxes.append(hitbox)
                    elif event.key == pygame.K_k:
                        self.player.try_dash()

        return True

    def update(self, dt: float):
        if self.state != "playing":
            return

        keys = pygame.key.get_pressed()
        move_dir = vec_from_keys(keys)

        self.elapsed += dt
        self.player.update(dt, move_dir)

        self.spawn_timer -= dt
        if self.spawn_timer <= 0 and len(self.enemies) < CONFIG.max_enemies:
            self.enemies.append(spawn_enemy())
            self.spawn_timer = CONFIG.enemy_spawn_interval

        for enemy in self.enemies:
            enemy.update(dt, self.player.pos)

            if enemy.rect().colliderect(self.player.rect()):
                self.player.take_damage(enemy.contact_damage)

        # 攻击判定
        alive_hitboxes = []
        for hitbox in self.hitboxes:
            if hitbox.update(dt):
                alive_hitboxes.append(hitbox)
            for enemy in self.enemies:
                if hitbox.rect.colliderect(enemy.rect()):
                    enemy.take_damage(hitbox.damage)
        self.hitboxes = alive_hitboxes

        # 清理死亡敌人
        remaining = []
        for enemy in self.enemies:
            if enemy.hp <= 0:
                self.kills += 1
                self.player.energy = min(self.player.max_energy, self.player.energy + 8)
            else:
                remaining.append(enemy)
        self.enemies = remaining

        if self.player.hp <= 0:
            self.state = "game_over"

        if self.elapsed >= CONFIG.survival_time:
            self.state = "victory"

    def draw_background(self):
        self.screen.fill((16, 18, 28))
        grid = CONFIG.background_grid_size

        for x in range(0, CONFIG.width, grid):
            pygame.draw.line(self.screen, (28, 31, 45), (x, 0), (x, CONFIG.height))
        for y in range(0, CONFIG.height, grid):
            pygame.draw.line(self.screen, (28, 31, 45), (0, y), (CONFIG.width, y))

        # 中央契约阵，占位视觉
        pygame.draw.circle(self.screen, (34, 42, 62), (CONFIG.width // 2, CONFIG.height // 2), 118, 2)
        pygame.draw.circle(self.screen, (26, 34, 52), (CONFIG.width // 2, CONFIG.height // 2), 72, 2)

    def draw(self):
        self.draw_background()

        for hitbox in self.hitboxes:
            hitbox.draw(self.screen)

        for enemy in self.enemies:
            enemy.draw(self.screen)

        self.player.draw(self.screen)
        draw_hud(self.screen, self.font, self.player, self.elapsed, self.kills, self.character_data)

        if self.state == "game_over":
            draw_center_message(
                self.screen,
                self.font_big,
                self.font,
                "COVENANT BROKEN",
                ["The sigil has faded.", "Press R to retry."],
            )
        elif self.state == "victory":
            draw_center_message(
                self.screen,
                self.font_big,
                self.font,
                "SIGIL AWAKENED",
                [f"You survived with {self.kills} kills.", "Press R to replay."],
            )

        pygame.display.flip()

    def run(self):
        running = True
        while running:
            dt = self.clock.tick(CONFIG.fps) / 1000
            running = self.handle_events()
            self.update(dt)
            self.draw()

        pygame.quit()


def run():
    Game().run()
