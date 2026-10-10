import pygame

SCREEN_WIDTH = 800  # 屏幕宽度
SCREEN_HEIGHT = 800  # 屏幕宽度
BUTTON_WIDTH = 150  # 按钮宽度
BUTTON_HEIGHT = 75  # 按钮高度
FPS = 60  # 游戏帧率
GAME_OVER = [0]  # 0代表游戏中，-1代表游戏失败，1代表游戏胜利，通过列表供全局使用
item_size = 40  # 定义组成世界的方块、敌人等大小
FLAG = [1]  # 标志，用于控制游戏成功/失败输出的语句，只让它输出一次
MAIN_MENU = [True]  # 主菜单状态，进入游戏后改为False
# 创建精灵组
enemy_group = pygame.sprite.Group()
fire_group = pygame.sprite.Group()
gear_group = pygame.sprite.Group()
spike_group = pygame.sprite.Group()
move_gear_group = pygame.sprite.Group()
coin_group = pygame.sprite.Group()
trophy_group = pygame.sprite.Group()


# 清空所有精灵组
def reset_groups():
    enemy_group.empty()
    fire_group.empty()
    gear_group.empty()
    spike_group.empty()
    move_gear_group.empty()
    coin_group.empty()
    trophy_group.empty()
