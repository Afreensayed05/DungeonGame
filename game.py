from abc import ABC, abstractmethod

class Character(ABC):

    def __init__(self,name,health):
        self.__name = name
        self.__health = health
    
    @property
    def name(self):
        return self.__name
    @property
    def health(self):
        return self.__health
    
    @health.setter
    def health(self, value):
        if value < 0:
            self.__health = 0
        elif value > 100:
            self.__health = 100
        else:
            self.__health = value

    @abstractmethod
    def attack(self, other):
        pass
    
    def __str__(self):
        return f"{self.__name} has {self.__health} health"
    

class Player(Character):
    def __init__(self,name,weapon = "Bare Hands",score = 0):
        super().__init__(name,100)
        self.weapon = weapon
        self.score = score

    def attack(self, other):
        damage = 20
        other.health -= damage
        print(f"{self.name} attacks {other.name} with {self.weapon} for {damage} damage!")
        print(f"{other.name} now has {other.health} health.")
    
    def pick_weapon(self,weapon):
        self.weapon = weapon
        print(f"{self.name} picked up {self.weapon}!")

    def show_stats(self):
        print(f"{self.name} - Health: {self.health}, Weapon: {self.weapon}, Score: {self.score}")

class Enemy(Character):
    enemy_count = 0
    def __init__(self,name,health = 60):
        super().__init__(name,health)
        Enemy.enemy_count += 1

    def attack(self, other):
        damage = 10
        other.health -= damage
        print(f"{self.name} attacks {other.name} for {damage} damage!")
        print(f"{other.name} now has {other.health} health.")

    @classmethod
    def get_count(cls):
        return cls.enemy_count
    
    def __str__(self):
        return f"{self.name} (Enemy) has {self.health} health"

class Boss(Enemy):
    def __init__(self,name,special_power,health = 150,):
        super().__init__(name,health)
        self.special_power = special_power

    def attack(self,other):
        damage = 30
        other.health -= damage
        print(f"{self.name} attacks {other.name} with {self.special_power} for {damage} damage!")
        print(f"{other.name} now has {other.health} health.")

    def __str__(self):
        return f"{self.name} (Boss) has {self.health} health and special power: {self.special_power}"
    
class Weapon:
    def __init__(self,name,damage):
        self.name = name
        self.damage = damage
    def __str__(self):
        return f"{self.name} (Damage: {self.damage})"
    
    @staticmethod
    def list_weapons():
        return [ 
            Weapon("Sword", 30),
            Weapon("Axe", 40),
            Weapon("magic Wand", 50),
        ]

class Game:
    def __init__(self):
        name = input("Enter your hero name: ")
        self.player = Player(name)                    # ✅ Player object
        self.enemies = [
            Enemy("Goblin"),
            Enemy("Orc", 70),
            Enemy("Troll", 80)
        ]                                             # ✅ Enemy objects
        self.boss = Boss("Dark Lord", "Fire Blast")   # ✅ Boss object
        self.weapons = Weapon.list_weapons()

    def start(self):
        print("="*40)
        print("   WELCOME TO DUNGEON QUEST!")
        print("="*40)
        print(f"\nHero: {self.player.name}")
        print("\nAvailable Weapons:")
        for i, w in enumerate(self.weapons):
            print(f"  {i+1}. {w}")

        # player picks weapon
        choice = int(input("\nPick weapon (1/2/3): ")) - 1
        self.player.pick_weapon(self.weapons[choice].name)
        self.player.show_stats()

        # start fights
        self.fight_enemies()

    def fight_enemies(self):
        for enemy in self.enemies:
            print(f"\n--- {enemy.name} appears! ---")
            print(enemy)

            while enemy.health > 0 and self.player.health > 0:
                self.player.attack(enemy)         # player attacks

                if enemy.health <= 0:
                    print(f"{enemy.name} defeated!")
                    self.player.score += 10
                    break

                enemy.attack(self.player)         # enemy attacks back

                if self.player.health <= 0:
                    print("YOU DIED! GAME OVER!")
                    return

        print("\nAll enemies defeated!")
        print(f"Score: {self.player.score}")
        self.fight_boss()                         # now face the boss!

    def fight_boss(self):
        print("\n" + "="*40)
        print("   FINAL BOSS APPEARS!")
        print("="*40)
        print(self.boss)

        while self.boss.health > 0 and self.player.health > 0:
            self.player.attack(self.boss)

            if self.boss.health <= 0:
                print("\n🏆 YOU DEFEATED THE BOSS!")
                print(f"FINAL SCORE: {self.player.score + 50}")
                return

            self.boss.attack(self.player)

            if self.player.health <= 0:
                print("\n💀 BOSS DEFEATED YOU! GAME OVER!")
                return
            

game = Game()
game.start()
        
