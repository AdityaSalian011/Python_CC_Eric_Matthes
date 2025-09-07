## 9-13. Dice:
from random import randint

class Dice:
    def __init__(self, sides=6):
        self.sides = sides

    def roll_dice(self):
        print(f'Rolling dice with {self.sides} sides.')
        dice_num = randint(1, self.sides)

        return dice_num
    

dice1 = Dice()
print('\n')
for _ in range(10):
    dice_side_num = dice1.roll_dice()
    print(dice_side_num)

dice2 = Dice(sides=10)
print('\n')
for _ in range(10):
    dice_side_num = dice2.roll_dice()
    print(dice_side_num)

dice3 = Dice(20)
print('\n')
for _ in range(10):
    dice_side_num = dice3.roll_dice()
    print(dice_side_num)
