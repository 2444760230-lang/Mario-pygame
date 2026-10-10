import pygame
from animation import *
from constants import item_size


class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.x = x + 10  # 偏移10像素调整位置
        self.y = y + 10  # 偏移10像素调整位置
        self.dx = 1  # x轴上的移动速度
        self.dy = 0  # y轴上的移动速度
        self.width = 30
        self.height = 30
        self.direction = -1  # 移动方向：-1=左，1=右
        self.distance = item_size * 4  # 巡逻总距离：4个方块（160像素）
        self.count_distance = self.distance // abs(self.dx)  # 到达终点所需帧数：160帧
        self.move_counter = 0  # 移动计数器，记录当前移动帧数
        self.rect = pygame.Rect(x, y, self.width, self.height)
        self.animation = {}  # 存储敌人动画的字典
        self.load_animation()  # 加载敌人动画
        self.image = self.animation["init_move"].split_frame[0]  # 设置初始图像（默认第一帧）
        self.state = "init_move"  # 设置敌人初始状态

    # 载入敌人动画
    def load_animation(self):
        image = {
            "init_move": pygame.image.load("asserts/img/enemies/init_move.png").convert_alpha(),
            "attack": pygame.image.load("asserts/img/enemies/attack.png").convert_alpha()
        }
        frame_width = 44
        frame_height = 30
        self.animation["init_move"] = Animation(image["init_move"], frame_width, frame_height, self.width, self.height,4)
        self.animation["attack"] = Animation(image["attack"], frame_width, frame_height, self.width, self.height, 5)

    # 更新敌人动画
    def update_animation(self):
        if self.state == "init_move":
            self.image = self.animation["init_move"].update()
        elif self.state == "attack":
            self.image = self.animation["attack"].update()
        # 根据敌人移动方向，调整图片方向
        if self.direction == 1:
            self.image = pygame.transform.flip(self.image, True, False)

    # 自动移动（来回巡逻）
    def auto_move(self):
        # 如果direction=1向右移动，direction=-1向左移动
        self.x += self.dx * self.direction
        # 移动计数器加1，记录当前方向已经移动的帧数
        self.move_counter += 1
        # 检查是否达到设置的移动距离
        if self.move_counter >= self.count_distance:
            self.direction *= -1
            # 重置移动计数器，为新的移动方向开始计数
            self.move_counter = 0

    # 检测玩家距离并切换动画状态
    def check_player_distance(self, player_x, player_y, player_width=40, player_height=40, x_distance=35, y_range=40):
        # 由于生成rect的时候默认为坐标的左上角，所以需要单独计算玩家和陷阱的中心位置
        player_x_center = player_x + (player_width / 2)
        player_y_center = player_y + (player_height / 2)
        enemy_x_center = self.x + (self.width / 2)
        enemy_y_center = self.y + (self.height / 2)
        # 检查Y轴是否在允许范围内
        if abs(player_y_center - enemy_y_center) > y_range:
            #  如果y轴差距过大，不触发攻击动画，避免了在y轴上离该陷阱很远还能检测到的问题
            self.state = "init_move"
            return
        # 计算距离
        distance = abs(player_x_center - enemy_x_center)
        if distance < x_distance:
            # 玩家在触发距离内，根据方向设置攻击动画
            self.state = "attack"
        else:
            # 玩家远离，恢复初始动画
            self.state = "init_move"

    # 更新敌人行为
    def update(self, screen, player_x=False, player_y=False):
        # 自动移动（来回巡逻）
        self.auto_move()
        # 根据玩家与敌人x轴的距离，自动切换攻击动画
        if player_x and player_y:
            self.check_player_distance(player_x, player_y)
        # 应用动画
        self.update_animation()
        # 更新敌人位置
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
