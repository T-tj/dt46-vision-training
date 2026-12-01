# 🌻 Plants vs. Zombies - Python OOP 核心引擎 🧟

这是一个基于 Python **面向对象编程（OOP）** 实现的“植物大战僵尸”核心逻辑引擎。项目采用高度模块化的分层架构，实现了全局资源管理，以及实体间的交互逻辑。

---

## 📁 项目目录结构
```text

项目采用了清晰的 **"基类 → 契约 → 实体 → 入口"** 四层架构：

Plants_vs_Zombies/
├── base/                          # 基础层：全局通用基类
│   └── game_object.py             # 游戏对象基类（管理坐标、存活状态等）
├── contracts/                     # 契约层：定义枚举与接口规范
│   ├── enums.py                   # 游戏常量与类型定义
│   └── interfaces.py              # 抽象接口（如：可攻击、可生产阳光）
├── entities/                      # 实体层：所有游戏角色的具体实现
│   ├── bullets/                   # 子弹类
│   │   ├── pea.py                 # 普通豌豆
│   │   └── ice_pea.py             # 寒冰豌豆（减速效果）
│   ├── plants/                    # 植物类
│   │   ├── __init__.py            # 统一导入口
│   │   ├── plant_base.py          # 植物基类
│   │   ├── peashooter.py          # 豌豆射手
│   │   ├── sunflower.py           # 向日葵
│   │   └── snowpea.py             # 寒冰射手
│   └── zombies/                   # 僵尸类
│       ├── __init__.py            # 统一导入口
│       ├── zombie_base.py         # 僵尸基类
│       ├── normal_zombie.py       # 普通僵尸
│       ├── cone_zombie.py         # 路障僵尸
│       └── polevaulter_zombie.py  # 撑杆跳僵尸
├── game_state.py                  # 全局状态管理（阳光）
├── main.py                        # 游戏入口与主循环
├── README.md                      # 项目说明文档
└── .gitignore                     # gti忽略配置

```
---

## ✨ 核心特性

### 1. 契约式编程（接口驱动）

通过 `contracts/interfaces.py` 定义抽象行为契约：
接口   含义   实现类
`Attackable`   可攻击（发射子弹）   豌豆射手、寒冰射手
`SunProducer`   可生产阳光   向日葵

### 2. 分层架构设计
```text

┌─────────────────────────────────────────┐
│           main.py（入口层）              │  ← 主循环调度
├─────────────────────────────────────────┤
│         entities/（实体层）              │  ← 具体角色行为
├─────────────────────────────────────────┤
│         contracts/（契约层）             │  ← 接口与枚举
├─────────────────────────────────────────┤
│         base/（基类层）                  │  ← 通用能力
└─────────────────────────────────────────┘

```
### 3. 主循环架构

游戏主循环采用固定时间步长（~60 FPS）驱动所有实体更新：

python
while True:
    delta_time = 0.016

    # 1. 更新植物（产生子弹/阳光）
    for plant in plants:
        bullet = plant.update(delta_time, zombies)
        if bullet:
            bullets.append(bullet)

    # 2. 更新子弹（移动 + 碰撞检测）
    for bullet in bullets:
        bullet.update(delta_time, zombies)
    bullets = [b for b in bullets if b.is_alive]

    # 3. 更新僵尸（移动 + 啃咬植物）
    for zombie in zombies:
        zombie.update(delta_time, plants)

    time.sleep(0.016)

### 4. 子弹碰撞与伤害系统

- **碰撞检测**：子弹与僵尸的矩形包围盒实时检测
- **伤害结算**：僵尸基类 `take_damage(damage)` 统一扣血
- **子弹销毁**：命中后标记 `is_alive = False`，主循环自动清理

### 5. 死亡回调机制

僵尸死亡时触发 `on_death()` 方法，输出角色专属语音彩蛋（"歪比"、"巴卜"等）。

---

## 🎮 已实现实体


### 植物
```text
名称     阳光消耗   特殊能力
向日葵    50       每 10 秒生产 50 阳光
豌豆射手  100      每秒发射一颗豌豆（伤害 20）
寒冰射手  175      每秒发射寒冰豌豆（伤害 20 + 减速）
```
### 僵尸
```text
名称        血量   伤害/秒   特殊能力
普通僵尸     200    100     无
路障僵尸     560    100     路障提供额外护甲
撑杆跳僵尸   333    100     跳跃越过第一株植物
```
### 子弹
```text
名称      伤害   特殊效果
豌豆      20    无
寒冰豌豆   20    命中后僵尸减速 50%

```
---

## 🚀 运行方式

```bash
python3 main.py

运行后终端将输出：
- ✅ 种植成功的植物及花费
- 🌱 豌豆射手开火日志
- 💀 僵尸受伤与死亡日志
- 📊 当前植物数、僵尸数统计

```
---

## 🛠 开发规范

### 新增植物

1. 在 `entities/plants/` 下新建文件，继承 `PlantBase` 并实现对应接口
2. 在 `__init__.py` 中导出该类
3. 如需工厂支持，在 `PlantFactory` 中注册

### 新增僵尸

1. 在 `entities/zombies/` 下新建文件，继承 `ZombieBase`
2. 重写 `on_death()` 方法，添加死亡语音彩蛋
3. 在 `__init__.py` 中导出

---

## 📌 技术栈

- **Python 3.8+**
- **OOP**：继承、多态、封装、抽象类
- **设计模式**：策略模式、模板方法模式
- **架构风格**：分层架构 + 契约式编程