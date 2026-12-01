class Rect:
    """碰撞检测与位置管理"""
    def __init__(self,x,y,width,height):
            self.x = x
            self.y = y
            self.width = width
            self.height = height

    @property
    def left(self):
        return self.x
    
    @property
    def right(self):
        return self.x + self.width

    @property
    def top(self):
        return self.y

    @property
    def bottom(self):
        return self.y + self.height
    
    @property
    def center(self):
        return (self.x + self.width / 2, self.y + self.height / 2)

    @property
    def topleft(self):
        return (self.x, self.y)

    @topleft.setter
    def topleft(self, value):
        self.x, self.y = value

    def colliderect(self, other: "Rect") -> bool:
        """
        判断两个矩形是否碰撞（重叠）。
        逻辑：只要有一个边不重叠，就没有碰撞。
        """
        # 如果我的右边 <= 对方的左边，说明我在对方左侧，没撞上
        if self.right <= other.left:
            return False
        # 如果我的左边 >= 对方的右边，说明我在对方右侧，没撞上
        if self.left >= other.right:
            return False
        # 如果我的下边 <= 对方的上边，说明我在对方上方，没撞上
        if self.bottom <= other.top:
            return False
        # 如果我的上边 >= 对方的下边，说明我在对方下方，没撞上
        if self.top >= other.bottom:
            return False
        # 以上都不成立，说明重叠
        return True


class GameObject:
    """所有物体的基类"""
    def __init__(self,x,y,width,height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.is_alive = True

    def get_rect(self) -> Rect:
        """获取当前物体的碰撞体积"""
        rect = Rect(self.x,self.y,self.width,self.height)
        return rect

    def update(self,delta_time:float):
        """每帧更新逻辑，由子类重写"""
        pass


