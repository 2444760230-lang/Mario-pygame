import pygame
from animation import Animation


class Trophy(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.x = x
        self.y = y
        self.width = 40
        self.height = 40
        self.rect = pygame.Rect(x, y, self.width, self.height)
        self.animation = {}  # 存储动画的字典，键是状态名，值是Animation对象
        self.load_animation()  # 载入奖杯动画
        self.image = self.animation["trophy_init"].split_frame[0]  # 设置初始图像（动画第一帧）

    # 载入奖杯动画
    def load_animation(self):
        image = pygame.image.load("asserts/img/trophy/trophy.png")
        frame_width = 64
        frame_height = 64
        self.animation["trophy_init"] = Animation(image, frame_width, frame_height, self.width, self.height, 999)

    # 更新奖杯动画
    def update_animation(self):
        # 更新当前状态的动画，获取下一帧图像
        self.image = self.animation["trophy_init"].update()

    # 更新奖杯行为
    def update(self, screen):
        # 应用动画
        self.update_animation()

    # 画奖杯
    def draw(self, screen):
        screen.blit(self.image, self.rect)