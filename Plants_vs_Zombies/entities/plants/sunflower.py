from entities.plants.plant_base import Plant  
from contracts.enums import PlantsType
from contracts.interfaces import SunProducer

from game_state import sunshine # 引入阳光数据

class Sunflower(Plant, SunProducer):
    """向日葵"""

    def __init__(self, x, y):
        # 1. Plant 的构造函数（价格 70，血量 50）
        super().__init__(x, y, PlantsType.SUNFLOWER, cost=70, health=50)
        
        # 2. 专属属性
        self.produce_timer = 0.0
        self.produce_interval = 5.0  # 每 5.0 秒产生一个阳光

    @classmethod
    def set(cls, x, y):
        global sunshine       # 全局变量声明
        cost = 50
        if sunshine >= cost:
            sunshine -= cost
            print(f"✅ 成功建造向日葵！花费 {cost}，剩余阳光: {sunshine}")
            return cls(x, y)
        else:
            print(f"❌ 阳光不足！向日葵需要 {cost}，当前只有 {sunshine}")
            return None

    def produce_sun(self, delta_time: float):
        global sunshine       # 全局变量声明

        self.produce_timer += delta_time
        if self.produce_timer >= self.produce_interval:
            self.produce_timer = 0.0

            sunshine += 50  # ✅ 产阳光也修改 game_state 里的值
            print(f"☀️ 向日葵产生阳光！当前总阳光: {sunshine}")

    def update(self, delta_time: float, zombies=None):
        """每帧驱动产阳光逻辑"""
        self.produce_sun(delta_time)