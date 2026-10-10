from animation import *
from constants import item_size


class Trap(pygame.sprite.Sprite):
    def __init__(self, x, y, trap_type, world=None):
        super().__init__()
        self.x = x
        self.y = y
        self.trap_type = trap_type  # 根据不同类型号，区分不同的陷阱
        self.world = world
        self.load_move_attribute(self.trap_type)
        self.width = 40
        self.height = 40
        self.rect = pygame.Rect(x, y, self.width, self.height)
        self.img_name = None  # 根据不同陷阱，载入不同的名字，用于设置self.state初始状态
        self.load_move_attribute(self.trap_type)
        self.animation = {}
        self.load_animation()
        self.image = self.load_init_image()
        self.state = self.img_name

    # 陷阱载入特殊属性
    def load_move_attribute(self, trap_type):
        if trap_type == 1:  # 调整陷阱位置
            self.y = self.y - 1
        if trap_type == 3:  # 调整陷阱位置和大小
            self.y = self.y + 13
            self.width = 30
            self.height = 15
        if trap_type == 4:  # 只让会移动的陷阱拥有这些属性，其它普通陷阱不拥有
            self.dx = 1  # 用于会移动的特殊陷阱
            self.dy = 0  # 用于会移动的特殊陷阱
            self.direction = -1  # 移动方向：-1=左，1=右
            self.distance = item_size * 4  # 巡逻总距离：4个方块（160像素）
            self.count_distance = self.distance // abs(self.dx)  # 到达终点所需帧数：160帧
            self.move_counter = 0  # 移动计数器，记录当前移动帧数

    # 载入陷阱动画
    def load_animation(self):
        # 先处理单张图
        init_img = {
            1: ("fire_on", 16, 32, 8),
            2: ("gear_on", 38, 38, 10),
            3: ("spike_on", 16, 16, 6),
            4: ("mgear_init", 54, 52, 12),
        }
        name, frame_width, frame_height, FPS = init_img[self.trap_type]
        img = pygame.image.load(f"asserts/img/trap/{name}.png").convert_alpha()
        if self.trap_type in [1, 2, 3]:  # 单张图直接进入处理
            self.animation[name] = Animation(
                img, frame_width, frame_height, self.width, self.height, FPS
            )
        # 如果有多张图的（或者有自定义属性）
        elif self.trap_type == 4:  # 多张图或属性变化的，进入单独的进行处理
            self.width = 70  # 由于type 3类型的width变化了，所以init也需在此处理
            self.height = 70
            self.animation[name] = Animation(
                img, frame_width, frame_height, self.width, self.height, FPS
            )
            name = ["mgear_l", "mgear_r"]
            FPS = [4, 5]
            for i in range(len(name)):
                img = pygame.image.load(f"asserts/img/trap/{name[i]}.png").convert_alpha()
                self.animation[name[i]] = Animation(
                    img, frame_width, frame_height, self.width, self.height, FPS[i]
                )

    # 根据不同陷阱类型，载入不同img_name的名字，根据该名字加载对应的初始图片
    def load_init_image(self):
        if self.trap_type == 1:
            self.img_name = "fire_on"
        if self.trap_type == 2:
            self.img_name = "gear_on"
        if self.trap_type == 3:
            self.img_name = "spike_on"
        if self.trap_type == 4:
            self.img_name = "mgear_init"
        return self.animation[self.img_name].split_frame[0]

    # 更新陷阱动画
    def update_animation(self):
        self.image = self.animation[self.state].update()

    # 特殊陷阱移动（如：移动齿轮）
    def gear_auto_move(self):
        self.x += self.dx * self.direction
        self.move_counter += 1
        if self.move_counter >= self.count_distance:
            self.direction *= -1
            self.move_counter = 0

    # 检测玩家距离并切换动画状态
    def check_player_distance(self, player_x, player_y, player_width=40, player_height=40, x_distance=80, y_range=40):
        if self.trap_type == 4:  # 只对移动齿轮有效
            # 由于生成rect的时候默认为坐标的左上角，所以需要单独计算玩家和陷阱的中心位置
            player_x_center = player_x + (player_width / 2)
            player_y_center = player_y + (player_height / 2)
            mgear_x_center = self.x + (self.width / 2)
            mgear_y_center = self.y + (self.height / 2)
            # 检查Y轴是否在允许范围内
            if abs(player_y_center - mgear_y_center) > y_range:
                #  如果y轴差距过大，不触发攻击动画，避免了在y轴上离该陷阱很远还能检测到的问题
                self.state = "mgear_init"
                return
            # 计算距离
            distance = abs(player_x_center - mgear_x_center)
            if distance < x_distance:
                # 玩家在触发距离内，根据方向设置攻击动画
                if player_x < self.x:  # 玩家在左边
                    self.state = "mgear_l"
                else:  # 玩家在右边
                    self.state = "mgear_r"
            else:
                # 玩家远离，恢复初始动画
                self.state = "mgear_init"

    # 特殊陷阱攻击玩家
    def trap_attack(self, player_x):
        if player_x < self.x:  # 如果玩家在左边
            self.state = "mgear_l"
        else:  # 如果玩家在右边
            self.state = "mgear_r"

    # 更新陷阱
    def update(self, screen, player_x=False, player_y=False):
        # 自动移动（来回巡逻）
        if self.trap_type == 4:
            self.gear_auto_move()
            if player_x and player_y:
                self.check_player_distance(player_x, player_y)
        # 应用动画
        self.update_animation()
        # 更新位置
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)