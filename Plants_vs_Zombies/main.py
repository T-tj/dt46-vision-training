from entities.plants import Peashooter, Sunflower, SnowPea
from entities.zombies import NormalZombie, ConeZombie, PoleVaulterZombie
from game_state import sunshine
import time

# ========== 游戏入口 ==========
if __name__ == "__main__":

    # --- 1. 建造植物 ---
    peashooter1 = Peashooter.set(300, 100)
    sunflower1 = Sunflower.set(300, 200)
    peashooter2 = Peashooter.set(300, 300)
    snowpea1 = SnowPea.set(200,700)


    # --- 2. 收集建造成功的植物 ---
    plants = []
    for p in [peashooter1, sunflower1, peashooter2]:
        if p is not None:          # set() 阳光不足时返回 None
            plants.append(p)       # 只把成功的放进列表

    # --- 3. 生成僵尸 ---
    zombies = []
    zombies.append(NormalZombie(800, 100))
    zombies.append(PoleVaulterZombie(800, 300))
    zombies.append(ConeZombie(800, 700))

    # --- 4. 子弹 ---
    bullets = []

    # --- 5. 游戏主循环 ---
    print(f"\n🎮 游戏开始！初始阳光: {sunshine}")
    print(f"共有 {len(plants)} 株植物，{len(zombies)} 只僵尸\n")

    while True:
        delta_time = 0.016

        # 更新植物（收集新产生的子弹）
        for plant in plants:
            bullet = plant.update(delta_time, zombies)
            if bullet:
                bullets.append(bullet)

        # 更新子弹（传 zombies 进去做碰撞检测）
        for bullet in bullets:
            bullet.update(delta_time, zombies)
        # 清理死掉的子弹
        bullets = [b for b in bullets if b.is_alive]

        # 更新僵尸（传入植物列表）
        for zombie in zombies:
            zombie.update(delta_time, plants)

        time.sleep(0.016)