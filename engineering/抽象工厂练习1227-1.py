from abc import ABC, abstractmethod

#装备类定义
class Weapon(ABC):

    @abstractmethod
    def show_info(self):
        pass

class WarriorWeapon(Weapon):

    def show_info(self):
        print("This is WarriorWeapon")

class MageWeapon(Weapon):

    def show_info(self):
        print("This is MageWeapon")

class Armor(ABC):

    @abstractmethod
    def show_info(self):
        pass

class WarriorArmor(Armor):

    def show_info(self):
        print("this is WarriorArmor")

class MageArmor(Armor):

    def show_info(self):
        print("this is MageArmor")

class Accessory(ABC):

    @abstractmethod
    def show_info(self):
        pass

class WarriorAccessory(Accessory):

    def show_info(self):
        print("this is WarriorAccessory")

class MageAccessory(Accessory):

    def show_info(self):
        print("this is MageAccessory")

#工厂类定义
class RoleFactory(ABC):

    @abstractmethod
    def create_role(self):
        pass

    @abstractmethod
    def create_weapon(self):
        pass

    @abstractmethod
    def create_armor(self):
        pass

    @abstractmethod
    def create_accessory(self):
        pass

class MageFactory(RoleFactory):

    def create_role(self):
        return Mage()

    def create_weapon(self):
        return MageWeapon()

    def create_armor(self):
        return MageArmor()

    def create_accessory(self):
        return MageAccessory()

class WarriorFactory(RoleFactory):

    def create_role(self):
        return Warrior()

    def create_weapon(self):
        return WarriorWeapon()

    def create_armor(self):
        return WarriorArmor()

    def create_accessory(self):
        return WarriorAccessory()

#角色类定义
class Role(ABC):

    def get_equipment(self, weapon, armor, accessory):
        self.weapon = weapon
        self.armor = armor
        self.accessory = accessory
    
    def show_equipment(self):
        self.weapon.show_info()
        self.armor.show_info()
        self.accessory.show_info()

class Mage(Role):

    pass

class Warrior(Role):

    pass

def get_role_factory():
    
    role_type = input()

    if(role_type == "mage"):
        return MageFactory()
    
    elif(role_type == "warrior"):
        return WarriorFactory()

def main():

    role_factory = get_role_factory()

    role = role_factory.create_role()
    
    weapon = role_factory.create_weapon()
    armor = role_factory.create_armor()
    accessory = role_factory.create_accessory()

    role.get_equipment(weapon, armor, accessory)

    role.show_equipment()

if __name__ == "__main__":
    main()