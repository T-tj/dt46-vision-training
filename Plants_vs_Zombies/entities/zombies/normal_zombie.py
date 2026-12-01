from entities.zombies.zombie_base import Zombie
from contracts.enums import ZombiesType


class NormalZombie(Zombie):
    """普通僵尸"""

    def __init__(self, x, y):
        super().__init__(
            x=x,
            y=y,
            zombie_type = ZombiesType.NORMAL,
            health = 100,
            speed = 20.0  # 每秒移动 50 像素
        )

    def on_death(self):
        print("普通僵尸: 歪比！！！")