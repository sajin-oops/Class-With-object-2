class Pubg:
    def __init__(self,name,health):
        self.name = name
        self.health = health
    def introduce(self):
        print(f"{self.name} has {self.health} health ")
Player_1 = Pubg("Solider",100)
player_2 = Pubg("Sky",100)
Player_1.introduce()
player_2.introduce()

'''
O/P

Solider has 100 health 
Sky has 100 health 
'''