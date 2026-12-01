from base.game_object import GameObject
from contracts.enums import ZombiesType
from contracts.interfaces import Movable

class Zombie(GameObject,Movable):
    """僵尸基类：所有僵尸共有的逻辑"""

    def __init__(self, x, y, zombie_type: ZombiesType, health: int, speed: float):
        # 传入位置、宽高（僵尸默认 40x80）
        super().__init__(x, y, 40, 80)
        
        self.zombie_type = zombie_type
        self.health = health
        self.max_health = health
        self.speed = speed  
        self.original_speed = speed
        self.is_eating = False 
        self.is_slowed = False 
        self.eat_damage = 10    # 每秒对植物造成的伤害
        self.eat_timer = 0.0    # 咬合计时器
        self.slow_timer = 0.0   # 减速计时器

    def update(self, delta_time, plants):
        """
        僵尸的通用逻辑：
        1. 如果没有在吃东西 → 向左移动
        2. 如果在吃东西 → 扣植物血量
        """
        if self.is_eating:
            self._process_eating(delta_time)
        else:
            self.move(delta_time)

        # 检查死亡
        if self.health <= 0 and self.is_alive:
            self.on_death()
            self.is_alive = False

        # 减速自动恢复
        if self.is_slowed:
            self.slow_timer += delta_time  # 累加时间（相当于记录和被击中时的时间差）
            
            if self.slow_timer >= self.slow_duration:
                # 差值超过了 5 秒，恢复原速
                self.speed = self.original_speed
                self.is_slowed = False
                print(f"🔥 减速结束，{self.zombie_type.name} 恢复原速！")

    def move(self, delta_time):
        """向左移动"""
        self.x -= self.speed * delta_time

    def _process_eating(self, delta_time,target_plant):
        """正在咬植物时的逻辑"""
        self.eat_timer += delta_time

        # 假设僵尸每 1 秒咬一口
        if self.eat_timer >= 1.0:
            self.eat_timer = 0.0  # 计时器归零，准备下一口
            
            # 1. 调用植物的扣血方法
            target_plant.take_damage(self.eat_damage)
            
            # 2. 检查植物是不是死了
            if not target_plant.is_alive:
                self.stop_eating()  # 植物死了，停止咬合，继续走

    def take_damage(self, damage: float):
        """僵尸受到伤害，扣减血量"""
        self.health -= damage
        print(f"💀 {self.zombie_type.name} 受到 {damage} 点伤害，剩余血量: {self.health}")

    def apply_slow(self, slow_speed, duration):
        """被寒冰子弹击中：直接修改速度，并重置计时器"""
        self.speed = slow_speed
        self.is_slowed = True
        self.slow_timer = 0.0         # 重置减速计时
        self.slow_duration = duration # 记录需要减速的总时长（比如 5 秒）
    
    def start_eating(self):
        """碰到植物时，停止移动，开始咬"""
        self.is_eating = True

    def stop_eating(self):
        """植物死了，继续走"""
        self.is_eating = False

    def on_death(self):
        """死亡表现"""
        pass