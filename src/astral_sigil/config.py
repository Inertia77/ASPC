from dataclasses import dataclass

@dataclass(frozen=True)
class GameConfig:
    title: str = "Astral Sigil: Pixel Covenant"
    width: int = 960
    height: int = 540
    fps: int = 60
    background_grid_size: int = 24

    player_speed: float = 260.0
    player_dash_speed: float = 680.0
    player_dash_duration: float = 0.14
    player_dash_cooldown: float = 0.65
    player_attack_cooldown: float = 0.22

    enemy_spawn_interval: float = 1.2
    max_enemies: int = 18
    survival_time: float = 60.0

CONFIG = GameConfig()
