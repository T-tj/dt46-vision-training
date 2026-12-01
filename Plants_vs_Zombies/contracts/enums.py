from enum import Enum,auto,unique

@unique
class PlantsType(Enum):
    """植物枚举"""
    SUNFLOWER = auto()
    PEASHOOTER = auto()
    SNOWPEA = auto()

@unique
class ZombiesType(Enum):
    """僵尸枚举"""
    NORMAL = auto()   # 普通僵尸
    CONE = auto()     # 路障僵尸
    VAULTER = auto()  # 撑杆跳僵尸

class GameState(Enum):
    MENU = "menu"
    PLAYING = "playing"
    PAUSED = "paused"
    GAME_OVER = "game_over"
