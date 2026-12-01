from base.game_object import GameObject
from contracts.interfaces import Movable


class IcePea(GameObject, Movable):
    """寒冰子弹"""

    def __init__(self, x, y):
        super().__init__(x, y, 20, 20)
        self.speed = 300.0
        self.damage = 30

    def move(self, delta_time):
        """实现 Movable: 向右飞"""
        self.x += self.speed * delta_time

    def launch(self, target):
            """发射子弹"""
            pass  # 豌豆直线飞行，不需要特别处理

    def update(self, delta_time, zombies):
        """每帧移动 + 碰撞检测"""
        self.move(delta_time)
        
        # 👇 检查是否撞到任何存活的僵尸
        for zombie in zombies:
            if zombie.is_alive and abs(self.x - zombie.x) < 40 and abs(self.y - zombie.y) < 40:
                zombie.take_damage(self.damage)  # 👈 扣血！
                self.is_alive = False  # 子弹消失
                return
        
        # 飞出右边界就销毁
        if self.x > 1200:
            self.is_alive = False

    def on_hit(self, target_zombie):
        """击中僵尸时触发扣血和减速"""
        target_zombie.take_damage(self.damage)
        # 速度减半（假设普通僵尸速度是50），持续5秒
        target_zombie.apply_slow(25.0, 5.0) 