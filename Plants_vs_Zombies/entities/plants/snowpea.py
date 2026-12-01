from entities.plants.plant_base import Plant
from contracts.enums import PlantsType
from contracts.interfaces import Attackable
from entities.bullets.ice_pea import IcePea  # 导入寒冰子弹

from game_state import sunshine

class SnowPea(Plant, Attackable):
    """寒冰射手"""

    def __init__(self, x, y):
        # 寒冰射手通常价格175，血量50
        super().__init__(x, y, PlantsType.SNOWPEA, cost=175, health=50)
        self.shoot_timer = 0.0
        self.shoot_interval = 1.5

    @classmethod
    def set(cls, x, y):
        global sunshine       # 全局变量声明
        cost = 175
        if sunshine >= cost:
            sunshine -= cost
            print(f"✅ 成功建造寒冰射手！花费 {cost}，剩余阳光: {sunshine}")
            return cls(x, y)
        else:
            print(f"❌ 阳光不足！寒冰射手需要 {cost}，当前只有 {sunshine}")
            return None

    def update(self, delta_time: float,zombies):
        self.shoot_timer += delta_time

        if self.shoot_timer >= self.shoot_interval:
            target = self.find_nearest_zombie_in_my_row(zombies)
            if target:
                self.shoot_timer = 0.0
                self.attack(target)
            else:
                pass  # 没目标时不重置，保持 ready 状态

    def attack(self, target):
        """发射子弹，返回子弹对象"""
        bullet = IcePea(self.x + 40, self.y)
        bullet.launch(target)
        print(f"💠 寒冰射手在 ({self.x}, {self.y}) 开火了！目标：{target.zombie_type.name}")
        return bullet  # 👈 把子弹交给 main.py 统一管理