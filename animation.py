import pygame


class Animation:
    def __init__(self, image, frame_width, frame_height, tran_width, tran_height, frame_speed, loop=True):
        # 要进行动画处理的图片对象
        self.image = image
        # 该图片的每帧大小
        self.frame_width = frame_width
        self.frame_height = frame_height
        # 对图片进行缩放处理，在创建对象的时候传入
        self.tran_width = tran_width
        self.tran_height = tran_height
        # 换帧的速度，规定帧计数器每达到几帧换该图片的下一帧，对不同对象的图片进行灵活处理
        self.frame_speed = frame_speed
        # 检测是否循环播放动画
        self.loop = loop
        # 检测动画是否播放完毕
        self.finished = False
        # 进行分割后的图片，全为单帧（包括单帧/多帧图片的处理）
        self.split_frame = self.handle_image()
        # 帧计数器，即实现FPS的每几帧换该图片的下一帧
        self.counter = 0
        # 该图片当前（最新）的帧索引
        self.cur_index = 0

    # 对单帧/多帧的图片统一进行分割处理，不设if和else分别处理不同情况
    # 处理后返回列表，在初始化的时候进行调用处理，防止每次都要进行该步骤
    # 即初始化后，就会有分割完的图片，方便下一步进行动画处理
    def handle_image(self):
        frame_list = []
        total_frames = self.image.get_width() // self.frame_width
        for i in range(total_frames):
            x_left = self.frame_width * i
            y_top = 0
            cur_flame = self.image.subsurface(x_left, y_top, self.frame_width, self.frame_height)
            frame_list.append(pygame.transform.scale(cur_flame, (self.tran_width, self.tran_height)))
        return frame_list

    # 更新动画
    def update(self):
        self.counter += 1
        if self.counter >= self.frame_speed:
            self.counter = 0
            self.cur_index += 1
            # 检查该动画是否结束，即是否到达该动画的最后一帧，如果已经到最后一帧
            if self.cur_index >= len(self.split_frame):
                if self.loop:
                    self.cur_index = 0
                else:
                    self.cur_index = len(self.split_frame) - 1
                    self.finished = True
        return self.split_frame[self.cur_index]