from abc import ABC,abstractmethod

class Attackable(ABC):
    """可攻击凭证"""
    @abstractmethod
    def attack(self,target):
        pass

class SunProducer(ABC):
    """阳光产生凭证"""
    @abstractmethod
    def produce_sun(self,delta_time):
        pass

class Movable(ABC):
    """可移动凭证"""
    @abstractmethod
    def move(self,delta_time):
        pass