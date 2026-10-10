from animation import *
from constants import *


class Player(pygame.sprite.Sprite):
    # 玩家属性
    def __init__(self, x, y, world):
        super().__init__()
        self.x = x
        self.y = y
        self.init_x = x  # 保存初始位置（用于重置）
        self.init_y = y  # 保存初始位置（用于重置）
        self.dx = 0  # x轴方向的位移（非实际，可用于碰撞检测）
        self.dy = 0  # y轴方向的位移（非实际，可用于碰撞检测）
        self.width = 35
        self.height = 40
        self.x_speed = 3  # x轴速度
        self.y_speed = -17  # y轴速度（用于向上跳跃）
        self.jumped = False  # 人物的初始跳跃状态为False
        self.gravity = 1  # 重力参数
        self.direction = 1  # 控制人物的方向方向
        self.rect = pygame.Rect(x, y, self.width, self.height)
        self.player_state = "init"  # 初始化人物状态（状态名）
        self.animation = {}  # 用来存放动画的字典，通过animation[状态名]的方式来访问
        self.load_animation()  # 载入人物动画
        self.image = self.animation["init"].split_frame[0]
        self.world = world  # 引用World对象的实例化成员world，可用于碰撞检测等
        self.score = 0  # 初始化玩家分数为0

    # 载入人物动画
    def load_animation(self):
        image = {
            "init": pygame.image.load("asserts/img/players/init.png").convert_alpha(),
            "move": pygame.image.load("asserts/img/players/move.png").convert_alpha(),
            "jump": pygame.image.load("asserts/img/players/jump.png").convert_alpha(),
            "fall": pygame.image.load("asserts/img/players/fall.png").convert_alpha(),
            "die": pygame.image.load("asserts/img/players/die.png").convert_alpha()
        }
        frame_width = 32
        frame_height = 32
        self.animation["init"] = Animation(image["init"], frame_width, frame_height, self.width, self.height, 4)
        self.animation["move"] = Animation(image["move"], frame_width, frame_height, self.width, self.height, 5)
        self.animation["jump"] = Animation(image["jump"], frame_width, frame_height, self.width, self.height, 6)
        self.animation["fall"] = Animation(image["fall"], frame_width, frame_height, self.width, self.height, 999)
        self.animation["die"] = Animation(
            image["die"], 96, 96, self.width, self.height, 8, False)

    # 更新人物动画
    def update_animation(self):
        if self.player_state == "init":
            self.image = self.animation["init"].update()
        elif self.player_state == "move":
            self.image = self.animation["move"].update()
        elif self.player_state == "jump":
            self.image = self.animation["jump"].update()
        else:
            self.image = self.animation["fall"].update()
        # 根据方向键，调整图片方向
        if self.direction == -1:
            self.image = pygame.transform.flip(self.image, True, False)

    # 玩家移动
    def move(self, keyState):
        # 水平移动（因为人物始终受重力作用，跳跃后dy不为0，始终触发碰撞检测，所以在碰撞检测后再处理人物x轴的状态）
        if keyState[pygame.K_LEFT] or keyState[pygame.K_a]:
            self.dx = -self.x_speed
            self.direction = -1
        if keyState[pygame.K_RIGHT] or keyState[pygame.K_d]:
            self.dx = self.x_speed
            self.direction = 1
        # 垂直跳跃
        if (keyState[pygame.K_UP] or keyState[pygame.K_w] or keyState[pygame.K_SPACE]) and (not self.jumped):
            self.dy = self.y_speed  # 每次跳跃把y轴的速度设置为-25，向上
            self.jumped = True
            self.player_state = "jump"  # 更新人物状态为jump
        self.dy += self.gravity  # 利用重力控制人物y轴的速度，防止无限跳跃
        # 如果已经跳过了jumped状态为True，即判断为下落状态
        if self.dy > 0 and self.jumped:
            self.player_state = "fall"  # 更新人物状态为fall
        if self.dy > 5:  # 防止跳跃后，重力加速度不断增加，使下落速度越来越快，限制最大下落速度
            self.dy = 10
        # 方块碰撞检测（检测是否有阻挡，上面是无阻挡的理想情况）
        self.check_collision()
        # 检测与金币的碰撞
        self.check_col_coin()
        # 检测与敌人/陷阱的碰撞
        self.check_col_enemy()
        # 检测与特殊陷阱的碰撞
        self.check_col_moving_gear()
        # 更新人物在x轴上的状态
        if not self.jumped:
            if abs(self.dx) > 0:
                self.player_state = "move"
            else:
                self.player_state = "init"
        # 更新x和y坐标
        self.x += self.dx
        self.y += self.dy
        # 将x方向的位移量重置为0，y方向在第一次初始化后一直受重力影响，所以无需重置
        self.dx = 0

    # 方块碰撞检测
    def check_collision(self):
        for block in self.world.worldList:
            # 处理x轴方向的碰撞
            if block[1].colliderect(self.x + self.dx, self.y, self.width, self.height):
                if self.dx > 0:  # 向右移动撞到
                    self.dx = 0
                    self.x = block[1].left - self.width  # 调整x位置
                elif self.dx < 0:  # 向左移动撞到
                    self.dx = 0
                    self.x = block[1].right  # 调整x位置
            # 处理y轴方向的碰撞
            if block[1].colliderect(self.x, self.y + self.dy, self.width, self.height):
                # 如果跳跃后触碰到方块，则计算能跳的最高高度
                if self.dy < 0:
                    self.dy = block[1].bottom - self.rect.top
                    self.player_state = 'fall'  # 触碰方块立刻改变人物状态
                # 如果降落后触碰到方块，则计算能降落的最高高度
                elif self.dy >= 0:
                    self.dy = block[1].top - self.rect.bottom
                    self.jumped = False

    # 边界碰撞检测（把人物限制在屏幕里面）
    def check_border(self):
        if self.x < 0:
            self.x = 0
        if self.x > 760:
            self.x = 760
        if self.y < 0:
            self.y = 0

    #  金币碰撞检测
    def check_col_coin(self):
        col_coin = pygame.sprite.spritecollide(self, coin_group, True)
        for c in col_coin:
            self.score += 1

    #  敌人/普通陷阱/奖杯碰撞检测
    def check_col_enemy(self):
        # 定义需要检测的（敌人/普通陷阱精灵组）
        death_groups = [
            enemy_group, gear_group, move_gear_group,
            fire_group, spike_group
        ]
        for g in death_groups:
            if pygame.sprite.spritecollide(self, g, False):
                GAME_OVER[0] = -1  # 修改多个模块共享的GAME_OVER变量（-1为未通关）
                return  # 与其中一个精灵组的对象有碰撞，就返回不检测后面的
        # 通关碰撞检测
        if pygame.sprite.spritecollide(self, trophy_group, False):
            GAME_OVER[0] = 1  # 修改多个模块共享的GAME_OVER变量（1为未通关）

    # 特殊陷阱碰撞检测
    def check_col_moving_gear(self):
        trap_attacking = pygame.sprite.spritecollide(self, move_gear_group, False)  # 返回碰撞的陷阱列表
        if trap_attacking:  # 如果有被碰撞的陷阱
            for trap in trap_attacking:  # 将该陷阱对象取出来
                trap.trap_attack(self.x)  # 调用陷阱的攻击方法，更新动画
            GAME_OVER[0] = -1

    # 更新玩家行为
    def update(self, keyState):
        if GAME_OVER[0] == 0:
            # 玩家移动
            self.move(keyState)
            # 边界检测
            self.check_border()
            # 应用动画
            self.update_animation()
        # 更新人物位置
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
        if GAME_OVER[0] == -1:  # 如果玩家未通关
            self.image = self.animation["die"].update()  # 加载死亡动画

    # 画人物
    def draw(self, screen):
        screen.blit(self.image, self.rect)

    # 重置人物状态
    def reset(self):
        self.x = self.init_x
        self.y = self.init_y
        self.dx = 0
        self.dy = 0
        self.jumped = False
        self.direction = 1
        self.rect.x = self.x
        self.rect.y = self.y
        self.player_state = "init"
        self.image = self.animation["init"].split_frame[0]
        self.score = 0
        # 重置人物的死亡动画
        self.animation["die"].counter = 0
        self.animation["die"].cur_index = 0
        self.animation["die"].finished = False