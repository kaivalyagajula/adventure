#create character class
class Character:
    
    #constructor to initialize variables
    def __init__(self, name, role, attack_power):
        self.name = name
        self.role = role.lower()
        self.attack_power = max(1,min(50,attack_power))
        self.health = 100
        self.potions = 2

#game methods
#showing information for all character attributes
    def show_info(self):
        print(f"{self.name} | {self.role} | Health {self.health}/100 | Attack {self.attack_power} | Potions {self.potions}")

#attacking another character
    def attack(self, target):
        if self.health == 0:
            print(f"{self.name} died! They need to rest.")
            return

        if target.health == 0:
            print(f"{target.name} is already knocked out. Can't be attacked.")
            return

        target.health = max(0,self.attack_power-target.health)

        print(f"{self.name} attacks {target.name} for {self.attack_power} damage.")
        print(f"{target.name} has {target.health}/100 health remaining.")

        if target.health == 0:
            print(f"{target.name} has been knocked out!")

#using potion to restore 25 health, but dont go past 100
    def use_potion(self):
        if self.health == 0:
            print(f"{self.name} is knocked out and cannot use a potion.")
        elif self.health == 100:
            print(f"{self.name} already has full health!")
        elif self.potions == 0:
            print(f"{self.name} has no potions left")
        else:
            self.potions -= 1
            self.health = min(100,self.health+25)
            print(f"{self.name} restored health!")
            print(f"Health: {self.health}/100 | Potions: {self.potions}")

#increase attack power by 5, but no more than 50
    def train(self):
    #self.health == 0, knocked out and needs rest
        if self.health == 0:
            print(f"{self.name} is knocked out and needs rest.")
    #self.attackpower == 50, maximum attack power
        elif self.attack_power == 50:
            print(f"{self.name} at maximum attack power!")
    #else, add 50, trained successfuly, new attack power
        else:
            self.attack_power = max(50, self.attack_power+5)
            print(f"{self.name} trained successfully!")
            print(f"New attack power: {self.attack_power}")

#retore 30 health, no more than 100
    def rest(self):
        self.health = min(100, self.health+30)
        print(f"{self.name} rested")
        print(f"New health: {self.health}/100")

#change character name after removing spaces
    def change_name(self,new_name):
        new_name = new_name.strip()

        if new_name == "":
            print("Name cannot be blank!!")
            return False

        self.name = new_name
        print(f"Name changed to {self.name}!")
        return True
    
#change character role
    def change_role(self,new_role):
        new_role = new_role.strip().lower()

        if new_role not in ["warrior","mage","archer"]:
            print("ERROR. Role must be warrior, mage, or archer!")
            return False

        self.role = new_role
        print(f"Role changed to {self.role.capatilize()}!")
        return True

#change attack power if value is integer between 1 to 50
    def change_attack_power(self,new_power):
        if not isinstance(new_power,int) or not 1<=new_power <= 50:
            print("ERROR. Attack power has to be between 1 and 50.")
            return False

        self.attack_power =new_power
        print(f"Attack power changed to {self.attack_power}!")
        return True

        



            




    