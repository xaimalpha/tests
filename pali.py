# # class Solution:
# #     def isPalindrome(self, x: int) -> bool:
# #         orignal = x
# #         reversed = int(str(orignal)[::-1])

# #         if orignal < 0:
# #             return False
# #         elif orignal == reversed:
# #             return True
# #         else:
# #             return False


# # sol = Solution()
# # check = sol.isPalindrome(-121)
# # print(check)

# # x = 123

# # new = str(x)[::-1]
# # print(new)
# # print(type(new))




# import random
# import json
# import os


# # =========================
# # PARENT CLASS
# # =========================

# class Character:

#     def __init__(self, name, health, attack_power):
#         self.name = name
#         self.health = health
#         self.max_health = health
#         self.attack_power = attack_power

#     def attack(self):
#         damage = random.randint(
#             self.attack_power - 5,
#             self.attack_power + 5
#         )
#         return damage

#     def take_damage(self, damage):
#         self.health = max(0, self.health - damage)

#     def is_alive(self):
#         return self.health > 0


# # =========================
# # PLAYER CLASS
# # =========================

# class Player(Character):

#     def __init__(self, name, health=100, attack_power=15,
#                  level=1, xp=0, inventory=None):

#         super().__init__(name, health, attack_power)

#         self.level = level
#         self.xp = xp
#         self.inventory = inventory if inventory is not None else ["potion", "potion"]

#     def use_potion(self):

#         if "potion" not in self.inventory:
#             print("No potion available!")
#             return

#         if self.health == self.max_health:
#             print("Your health is already full!")
#             return

#         self.health = min(self.max_health, self.health + 30)
#         self.inventory.remove("potion")

#         print("Potion used! Health:", self.health)

#     def level_up(self):

#         while self.xp >= 100:
#             self.xp -= 100
#             self.level += 1
#             self.max_health += 20
#             self.health = self.max_health
#             self.attack_power += 5

#             print("\nLEVEL UP!")
#             print("New Level:", self.level)
#             print("Attack Power:", self.attack_power)


# # =========================
# # MONSTER CLASS
# # =========================

# class Monster(Character):

#     def __init__(self, name, health, attack_power, xp_reward):
#         super().__init__(name, health, attack_power)
#         self.xp_reward = xp_reward


# class Goblin(Monster):

#     def __init__(self):
#         super().__init__("Goblin", 40, 12, 50)

#     def attack(self):
#         return random.randint(8, 18)


# class Orc(Monster):

#     def __init__(self):
#         super().__init__("Orc", 70, 20, 75)

#     def attack(self):
#         return random.randint(15, 25)


# # =========================
# # BATTLE SYSTEM
# # =========================

# def battle(player):

#     monster = random.choice([Goblin(), Orc()])

#     print("\nA wild", monster.name, "appeared!")

#     while player.is_alive() and monster.is_alive():

#         print("\n----------------------")
#         print(player.name, "HP:", player.health)
#         print(monster.name, "HP:", monster.health)
#         print("----------------------")

#         print("1. Attack")
#         print("2. Use Potion")
#         print("3. Run")

#         choice = input("Choose: ").strip()

#         if choice == "1":

#             damage = player.attack()
#             monster.take_damage(damage)

#             print("You dealt", damage, "damage!")

#             if not monster.is_alive():
#                 print(monster.name, "defeated!")

#                 player.xp += monster.xp_reward
#                 print("XP gained:", monster.xp_reward)

#                 player.level_up()
#                 break

#         elif choice == "2":

#             player.use_potion()

#         elif choice == "3":

#             print("You escaped!")
#             return

#         else:
#             print("Invalid choice!")
#             continue

#         if monster.is_alive():

#             if random.random() < 0.20:
#                 print("You dodged the attack!")
#             else:
#                 damage = monster.attack()
#                 player.take_damage(damage)

#                 print(monster.name, "dealt", damage, "damage!")

#     if not player.is_alive():
#         print("\nGAME OVER!")


# # =========================
# # SAVE GAME
# # =========================

# def save_game(player):

#     data = {
#         "name": player.name,
#         "health": player.health,
#         "max_health": player.max_health,
#         "attack_power": player.attack_power,
#         "level": player.level,
#         "xp": player.xp,
#         "inventory": player.inventory
#     }

#     with open("save.json", "w") as f:
#         json.dump(data, f, indent=4)

#     print("Game saved successfully!")


# # =========================
# # LOAD GAME
# # =========================

# def load_game():

#     try:

#         with open("save.json", "r") as f:
#             data = json.load(f)

#         player = Player(
#             data["name"],
#             data["health"],
#             data["attack_power"],
#             data["level"],
#             data["xp"],
#             data["inventory"]
#         )

#         player.max_health = data["max_health"]

#         print("Game loaded successfully!")
#         return player

#     except (FileNotFoundError, json.JSONDecodeError, KeyError, TypeError):
#         print("No valid save found!")
#         return None


# # =========================
# # MAIN MENU
# # =========================

# def main():

#     player = None

#     while True:

#         print("\n====== RPG GAME ======")
#         print("1. New Game")
#         print("2. Load Game")
#         print("3. View Player Status")
#         print("4. Start Battle")
#         print("5. Save Game")
#         print("6. Exit")

#         choice = input("Choose: ").strip()

#         if choice == "1":

#             name = input("Enter player name: ").strip()

#             if not name:
#                 print("Name cannot be empty!")
#                 continue

#             player = Player(name)
#             print("Welcome", player.name)

#         elif choice == "2":

#             loaded_player = load_game()

#             if loaded_player is not None:
#                 player = loaded_player

#         elif choice == "3":

#             if player is None:
#                 print("Start or load a game first!")
#                 continue

#             print("\nName:", player.name)
#             print("Level:", player.level)
#             print("Health:", player.health, "/", player.max_health)
#             print("Attack:", player.attack_power)
#             print("XP:", player.xp)
#             print("Inventory:", player.inventory)

#         elif choice == "4":

#             if player is None:
#                 print("Start or load a game first!")
#                 continue

#             if not player.is_alive():
#                 print("Game over! Start a new game.")
#                 continue

#             battle(player)

#         elif choice == "5":

#             if player is not None:
#                 save_game(player)
#             else:
#                 print("No player to save!")

#         elif choice == "6":

#             print("Goodbye!")
#             break

#         else:
#             print("Invalid choice!")


# if __name__ == "__main__":
#     main()


from datetime import datetime, timedelta

now = datetime.now()
print(now)                                  # abhi ka date-time
print(now.strftime("%d-%m-%Y"))             # format karna

d = datetime.strptime("2026-12-14", "%Y-%m-%d")   # string se date banana
print(d + timedelta(days=30))               # 14 din baad