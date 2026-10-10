import pygame


class Button:
    def __init__(self, x, y, image):
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.clicked = False  # 点击状态初始化为False

    # 画按钮
    def draw(self, screen):
        # 初始化动作为 False，表示按钮没有被点击
        action = False
        # 获取鼠标位置
        position = pygame.mouse.get_pos()
        # 检测鼠标是否被点击
        if self.rect.collidepoint(position):
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
                action = True  # 设置动作为 True，表示按钮被成功点击
                self.clicked = True  # 标记按钮已被点击，防止重复触发
        # 当鼠标左键松开时，重置点击状态
        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False  # 返回按钮是否被点击的状态
        # 画按钮
        screen.blit(self.image, self.rect)
        return action