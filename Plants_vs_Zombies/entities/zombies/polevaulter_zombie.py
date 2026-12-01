from entities.zombies.zombie_base import Zombie
from contracts.enums import ZombiesType

class PoleVaulterZombie(Zombie):
    """撑杆跳僵尸"""
    def __init__(self, x, y):
        super().__init__(
            x=x,
            y=y,
            zombie_type = ZombiesType.VAULTER,
            health = 100,
            speed = 20.0  # 每秒移动 50 像素
        )
        self.eat_damage = 20
        self.has_vaulted = False

    def update(self, delta_time, all_plants):
        if not self.is_alive:
            return

        # 1. 检测前方植物
        front_plant = self.get_front_plant(all_plants)

        if front_plant is not None:
            if not self.has_vaulted:
                self._vault()
                self.has_vaulted = True
            else:
                # 已经跳过了，开始啃食（自己传 target_plant）
                self._process_eating(delta_time, front_plant)
        else:
            # 没有植物挡路，继续走
            self.move(delta_time)

        # 2. 死亡检查（复用基类逻辑）
        if self.health <= 0 and self.is_alive:
            self.on_death()
            self.is_alive = False

    def get_front_plant(self, all_plants):
        """检测正前方同一行、预警距离内的最近植物"""
        closest_plant = None
        min_distance = float('inf')  #初始值为无穷大

        for plant in all_plants:
            if abs(plant.y - self.y) >= 10:
                continue
            distance = self.x - plant.x
            if 0 < distance < 120 and distance < min_distance:
                min_distance = distance
                closest_plant = plant

        return closest_plant

    def _vault(self):
        """撑杆跳：瞬间位移越过植物"""
        self.x -= 120

    def on_death(self):
            print("撑杆跳僵尸: 歪比巴卜！！！")