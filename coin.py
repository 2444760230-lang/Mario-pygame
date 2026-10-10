import pygame
from animation import Animation


class Coin(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.x = x
        self.y = y
        self.width = 40
        self.height = 40
        self.rect = pygame.Rect(x, y, self.width, self.height)
        self.animation = {}  # 存储动画的字典
        self.load_animation()  # 调用方法加载金币动画
        self.image = self.animation["coin_init"].split_frame[0]  # 设置金币的初始图像（默认动画第一帧）

    # 载入金币动画
    def load_animation(self):
        image = pygame.image.load("asserts/img/coin/coin_init.png")
        frame_width = 16
        frame_height = 16
        self.animation["coin_init"] = Animation(image, frame_width, frame_height, self.width, self.height, 5)

    # 更新金币动画
    def update_animation(self):
        self.image = self.animation["coin_init"].update()

    # 更新金币行为
    def update(self, screen):
        # 应用动画
        self.update_animation()