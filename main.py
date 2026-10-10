from player import Player
from world import World
from button import Button
from data.map1 import *
from constants import *


def start_game():
    # 初始化
    pygame.init()
    # 创建窗口对象
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    # 设置窗口标题
    pygame.display.set_caption("像素闯关")
    # 创建图片对象
    background = pygame.image.load("asserts/img/backgrounds/windrise-background-4k.png")
    # 创建按钮对象
    start_img = pygame.image.load("asserts/img/button/start.png").convert_alpha()
    restart_img = pygame.image.load("asserts/img/button/reset.png").convert_alpha()
    exit_img = pygame.image.load("asserts/img/button/exit.png").convert_alpha()
    # 把图片缩放到填充满整个屏幕
    background = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))
    # 把按钮图片缩放
    exit_img = pygame.transform.scale(exit_img, (BUTTON_WIDTH, BUTTON_HEIGHT))
    start_img = pygame.transform.scale(start_img, (BUTTON_WIDTH, BUTTON_HEIGHT))
    restart_img = pygame.transform.scale(restart_img, (BUTTON_WIDTH, BUTTON_HEIGHT))
    # 创建帧率对象
    clock = pygame.time.Clock()
    # 运行标志
    running = True
    # 加载世界地图
    world = World(mapData)
    # 创建按钮
    start_button = Button(325, 362, start_img)
    restart_button = Button(325, 362, restart_img)
    exit_button = Button(325, 462, exit_img)
    # 初始化人物对象
    player1 = Player(50, 700, world)
    while running:
        # 填背景色
        screen.blit(background, (0, 0))
        # 获取事件
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        # 判断是否在主菜单，即刚开始进入游戏
        if MAIN_MENU[0]:
            # 绘制开始按钮并检测点击
            if start_button.draw(screen):
                # 点击开始按钮后，将主菜单状态设为False，进入游戏
                MAIN_MENU[0] = False
            # 绘制退出按钮并检测点击
            if exit_button.draw(screen):
                # 点击退出按钮后，将游戏运行标志设为False，退出游戏循环
                running = False
        else:
            keyState = pygame.key.get_pressed()
            # 更新人物
            player1.update(keyState)
            if GAME_OVER[0] == 0:
                # 更新敌人组
                enemy_group.update(screen, player1.x, player1.y)
                # 更新金币组
                coin_group.update(screen)
                # 更新陷阱组
                fire_group.update(screen)
                gear_group.update(screen)
                spike_group.update(screen)
                move_gear_group.update(screen, player1.x, player1.y)
                # 更新奖杯
                world.new_trophy.update(screen)
            # 画地图
            world.draw(screen)
            # 画人物
            player1.draw(screen)
            # 画敌人（用精灵组）
            enemy_group.draw(screen)
            # 画陷阱（用精灵组）
            fire_group.draw(screen)
            gear_group.draw(screen)
            spike_group.draw(screen)
            move_gear_group.draw(screen)
            # 画金币（用精灵组）
            coin_group.draw(screen)
            # 画奖杯
            world.new_trophy.draw(screen)
            # 如果玩家死亡/胜利
            if GAME_OVER[0] == -1 or GAME_OVER[0] == 1:
                # 如果玩家死亡
                if GAME_OVER[0] == -1 and FLAG[0] == 1:  # 通过flag标记位确保游戏结束只输出一次结束语句
                    print(f"很遗憾你没有通关，你获得了{player1.score}个金币，再接再厉！")
                    # 将FLAG设为0，防止重复输出死亡信息
                    FLAG[0] = 0
                # 如果玩家胜利
                if GAME_OVER[0] == 1 and FLAG[0] == 1:  # 通过flag标记位确保游戏结束只输出一次结束语句
                    print(f"恭喜你成功通关，你获得了{player1.score}个金币，可点击按钮继续！")
                    # 将FLAG设为0，防止重复输出通关信息
                    FLAG[0] = 0
                # 绘制重置按钮，并检查是否被点击
                if restart_button.draw(screen):
                    # 清空所有精灵组
                    reset_groups()
                    # 重新加载游戏地图
                    world = World(mapData)
                    # 重置玩家状态
                    player1.reset()
                    # 玩家引用重新加载的游戏地图
                    player1.world = world
                    # 设置游戏状态为0（游戏中）
                    GAME_OVER[0] = 0
                    # 重置FLAG为1，为下一次游戏结束输出语句做准备
                    FLAG[0] = 1
                if exit_button.draw(screen):
                    running = False
        # 更新画布
        pygame.display.update()
        # 设置帧率
        clock.tick(FPS)


if __name__ == "__main__":
    start_game()
    # 退出pygame
    pygame.quit()
