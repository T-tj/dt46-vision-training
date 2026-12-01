from base.game_object import GameObject
from contracts.enums import PlantsType

class Plant(GameObject):
    def __init__(self,x,y,plant_type:PlantsType,cost:int,health:int):
        super().__init__(x,y,50,50)
        self.plant_type = plant_type
        self.cost = cost
        self.health = health
        self.cooldown_timer = 0.0

    def take_damage(self, damage: int):
        """被僵尸咬时扣血"""
        self.health -= damage
        
        # 检查死亡
        if self.health <= 0:
            self.is_alive = False
            print(f"{self.plant_type.name} 被吃掉了！")

    def find_nearest_zombie_in_my_row(self, zombies):
        """
        在同一行（y 坐标相近）的僵尸中，找到距离自己最近的那只
        """
        nearest = None
        min_distance = float('inf')
        
        for zombie in zombies:
            if not zombie.is_alive:
                continue
            # y 坐标接近（±30 像素内视为同一行）
            if abs(zombie.y - self.y) < 30:
                # 僵尸必须在植物右侧（x 更大）
                distance = zombie.x - self.x
                if 0 < distance < min_distance:
                    min_distance = distance
                    nearest = zombie
    
        return nearest
            
    def update(self,delta_time):
        pass
