from entities.zombies.zombie_base import Zombie
from contracts.enums import ZombiesType

class ConeZombie(Zombie):
    """铁桶僵尸"""
    def __init__(self, x, y):
        super().__init__(
            x=x,
            y=y,
            zombie_type = ZombiesType.CONE,
            health = 120,
            speed = 20.0  # 每秒移动 50 像素
        )
        self.armor = 20

    def on_death(self):
            print("铁桶僵尸: 巴卜！！！")
