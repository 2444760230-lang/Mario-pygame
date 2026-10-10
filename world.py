from coin import Coin
from enemy import Enemy
from trap import Trap
from final_point import Trophy
from constants import *


class World:
    def __init__(self, data):
        self.worldList = []
        self.block_img = [
            pygame.image.load("asserts/img/blocks/grass.png"),
            pygame.image.load("asserts/img/blocks/brick.png")
        ]
        self.new_enemy = None
        self.new_trap = None
        self.new_coin = None
        self.new_trophy = None
        self.load_world(data, self.block_img)

    def load_world(self, data, block_img):
        row_count = 0
        for row in data:
            column_count = 0
            for column in row:
                if column == 1 or column == 9:
                    if column == 1:
                        tile_img = block_img[0]
                    else:
                        tile_img = block_img[1]
                    img = pygame.transform.scale(tile_img, (item_size, item_size))
                    img_rect = img.get_rect()
                    img_rect.x = column_count * item_size
                    img_rect.y = row_count * item_size
                    val = (img, img_rect)
                    self.worldList.append(val)
                if column == 2:
                    self.new_enemy = Enemy(column_count * item_size, row_count * item_size)
                    enemy_group.add(self.new_enemy)  # type: ignore
                if column in [3, 4, 5, 6]:  # 类型跟标识符有关系，即type=column-2
                    self.new_trap = Trap(column_count * item_size, row_count * item_size, column-2, self)
                    if column == 3:  # 根据不同标识符，将陷阱加入不同的精灵组
                        fire_group.add(self.new_trap)  # type: ignore
                    if column == 4:
                        gear_group.add(self.new_trap)  # type: ignore
                    if column == 5:
                        spike_group.add(self.new_trap)  # type: ignore
                    if column == 6:
                        move_gear_group.add(self.new_trap)  # type: ignore
                if column == 7:
                    self.new_coin = Coin(column_count * item_size, row_count * item_size)
                    coin_group.add(self.new_coin)  # type: ignore
                if column == 8:
                    self.new_trophy = Trophy(column_count * item_size, row_count * item_size)
                    trophy_group.add(self.new_trophy)
                column_count += 1
            row_count += 1

    def draw(self, screen):
        for column in self.worldList:
            screen.blit(column[0], column[1])