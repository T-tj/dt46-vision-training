from entities.plants.plant_base import Plant
from contracts.enums import PlantsType
from contracts.interfaces import Attackable
from entities.bullets.pea import Pea

from game_state import sunshine

class Peashooter(Plant, Attackable):
    """豌豆射手"""

    def __init__(self, x, y):
        # 1. 调用 Plant 的构造函数，传入品种、价格(100)和血量(50)
        super().__init__(x, y, PlantsType.PEASHOOTER, cost=100, health=50)
        
        # 2. 专属属性：射击计时器
        self.shoot_timer = 0.0
        self.shoot_interval = 1.5  # 每 1.5 秒发射一颗豌豆

    @classmethod
    def set(cls, x, y):
        global sunshine       # 全局变量声明
        cost = 100
        if sunshine >= cost:
            sunshine -= cost  # ✅ 直接修改导入的变量
            print(f"✅ 成功建造豌豆射手！花费 {cost}，剩余阳光: {sunshine}")
            return cls(x, y)
        else:
            print(f"❌ 阳光不足！豌豆射手需要 {cost}，当前只有 {sunshine}")
            return None

    def update(self, delta_time: float, zombies):
        
        self.shoot_timer += delta_time
        
        # 当计时器大于等于 1.5 秒时，触发射击
        if self.shoot_timer >= self.shoot_interval:
            # 1. 寻找这一行离自己最近的僵尸
            target = self.find_nearest_zombie_in_my_row(zombies)
            
            if target:
                # 2. 找到了，重置计时器
                self.shoot_timer = 0.0
                # 3. 调用攻击方法
                return self.attack(target)  # 👈 返回子弹给 main.py
            else:
                return None  # 没发射就返回 None
                

    def attack(self, target):
        """发射子弹，返回子弹对象"""
        bullet = Pea(self.x + 40, self.y)
        bullet.launch(target)
        print(f"🌱 豌豆射手在 ({self.x}, {self.y}) 开火了！目标：{target.zombie_type.name}")
        return bullet  # 👈 把子弹交给 main.py 统一管理