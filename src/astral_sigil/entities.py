import random
from dataclasses import dataclass, field
import pygame

from .config import CONFIG
from .utils import clamp, safe_normalize
from .combat import Hitbox


@dataclass
class Player:
    pos: pygame.Vector2
    character_data: dict
    size: int = 26
    hp: int = 100
    max_hp: int = 100
    energy: float = 0
    max_energy: float = 100
    facing: pygame.Vector2 = field(default_factory=lambda: pygame.Vector2(1, 0))

    dash_timer: float = 0
    dash_cooldown_timer: float = 0
    attack_timer: float = 0
    invincible_timer: float = 0

    def rect(self) -> pygame.Rect:
        return pygame.Rect(int(self.pos.x - self.size / 2), int(self.pos.y - self.size / 2), self.size, self.size)

    def update(self, dt: float, move_dir: pygame.Vector2):
        if move_dir.length_squared() > 0:
            self.facing = move_dir

        self.attack_timer = max(0, self.attack_timer - dt)
        self.dash_cooldown_timer = max(0, self.dash_cooldown_timer - dt)
        self.invincible_timer = max(0, self.invincible_timer - dt)

        if self.dash_timer > 0:
            self.dash_timer -= dt
            self.pos += self.facing * CONFIG.player_dash_speed * dt
        else:
            self.pos += move_dir * CONFIG.player_speed * dt

        self.pos.x = clamp(self.pos.x, self.size / 2, CONFIG.width - self.size / 2)
        self.pos.y = clamp(self.pos.y, self.size / 2, CONFIG.height - self.size / 2)

        self.energy = clamp(self.energy + 12 * dt, 0, self.max_energy)

    def try_dash(self) -> bool:
        if self.dash_cooldown_timer > 0:
            return False

        self.dash_timer = CONFIG.player_dash_duration
        self.dash_cooldown_timer = CONFIG.player_dash_cooldown
        self.invincible_timer = CONFIG.player_dash_duration + 0.08
        return True

    def try_attack(self) -> Hitbox | None:
        if self.attack_timer > 0:
            return None

        self.attack_timer = CONFIG.player_attack_cooldown
        center = self.pos + self.facing * 34
        if abs(self.facing.x) >= abs(self.facing.y):
            rect = pygame.Rect(int(center.x - 28), int(center.y - 22), 56, 44)
        else:
            rect = pygame.Rect(int(center.x - 22), int(center.y - 28), 44, 56)
        return Hitbox(rect=rect, damage=18, lifetime=0.09)

    def take_damage(self, amount: int):
        if self.invincible_timer > 0:
            return
        self.hp = max(0, self.hp - amount)
        self.invincible_timer = 0.45

    def draw(self, surface: pygame.Surface):
        rect = self.rect()

        # 冲刺/无敌时闪烁
        if self.invincible_timer > 0 and int(self.invincible_timer * 18) % 2 == 0:
            color = (220, 250, 255)
        else:
            color = (120, 220, 255)

        # 主体
        pygame.draw.rect(surface, color, rect)

        # 内部刻印
        inner = rect.inflate(-10, -10)
        pygame.draw.rect(surface, (245, 245, 255), inner)

        # 面向方向的小箭头
        tip = self.pos + self.facing * 22
        pygame.draw.circle(surface, (255, 255, 255), (int(tip.x), int(tip.y)), 4)

        # 冲刺残影
        if self.dash_timer > 0:
            shadow_rect = rect.copy()
            shadow_rect.center = (int(self.pos.x - self.facing.x * 18), int(self.pos.y - self.facing.y * 18))
            pygame.draw.rect(surface, (80, 160, 210), shadow_rect, 2)


@dataclass
class Enemy:
    pos: pygame.Vector2
    size: int = 22
    hp: int = 36
    speed: float = 105.0
    contact_damage: int = 8
    hit_flash: float = 0

    def rect(self) -> pygame.Rect:
        return pygame.Rect(int(self.pos.x - self.size / 2), int(self.pos.y - self.size / 2), self.size, self.size)

    def update(self, dt: float, target: pygame.Vector2):
        direction = safe_normalize(target - self.pos)
        self.pos += direction * self.speed * dt
        self.hit_flash = max(0, self.hit_flash - dt)

    def take_damage(self, amount: int):
        self.hp -= amount
        self.hit_flash = 0.12

    def draw(self, surface: pygame.Surface):
        rect = self.rect()
        color = (255, 120, 140) if self.hit_flash <= 0 else (255, 235, 235)
        pygame.draw.rect(surface, color, rect)
        pygame.draw.rect(surface, (80, 20, 40), rect, 2)


def spawn_enemy() -> Enemy:
    side = random.choice(["top", "bottom", "left", "right"])
    margin = 32
    if side == "top":
        pos = pygame.Vector2(random.randint(0, CONFIG.width), -margin)
    elif side == "bottom":
        pos = pygame.Vector2(random.randint(0, CONFIG.width), CONFIG.height + margin)
    elif side == "left":
        pos = pygame.Vector2(-margin, random.randint(0, CONFIG.height))
    else:
        pos = pygame.Vector2(CONFIG.width + margin, random.randint(0, CONFIG.height))

    return Enemy(pos=pos)
