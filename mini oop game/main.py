from enemy import *
from Zombie import *
from Ogre import *


def battle(e1: Enemy,e2: Enemy):
    e1.talk()
    e2.talk()
    
    while e1.health_points > 0 and e2.health_points > 0:
        print("----------")
        e1.special_attack()
        e2.special_attack()
        print(f'{e1.get_type_of_enemy()}: {e1.health_points} HP LEFT')
        print(f'{e2.get_type_of_enemy()}: {e2.health_points} HP LEFT')
        e2.attack
        e1.health_points -= e2.attack_damage
        e1.attack
        e2.health_points -= e1.attack_damage
    print("----------")
    
    
    if e1.health_points >0 :
        print(f'{e1.get_type_of_enemy()} :WINS')
    else:
        print(f'{e2.get_type_of_enemy()} :WINS')

zombie = Zombie(10,1)
ogre = Ogre(20,3)

battle(zombie,ogre)

