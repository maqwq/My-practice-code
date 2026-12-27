from abc import ABC, abstractmethod

#角色部分
class Character(ABC):

    @abstractmethod
    def attack(self):
        pass

class Mage(Character):

    def attack(self):
        print("Mage is attacking")

class Warrior(Character):

    def attack(self):
        print("Warrior is attacking")

#工厂部分(创建逻辑)
class Factory(ABC):

    @abstractmethod
    def create(self):
        pass

class MageFactory(Factory):

    def create(self):
        mage = Mage()
        return mage

class WarriorFactory(Factory):

    def create(self):
        warrior = Warrior()
        return warrior

def get_factory():
    Type = input()

    if(Type == "warrior"):
        factory = WarriorFactory()
    elif(Type == "mage"):
        factory = MageFactory()

    return factory

#业务代码
def main():
    print("input mage or warrior: ")

    factory = get_factory()

    character = factory.create()

    character.attack()

if __name__ == "__main__":
    main()