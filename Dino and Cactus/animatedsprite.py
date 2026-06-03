import arcade

class AnimatedTimeSprite(arcade.Sprite):

    def __init__(self, textures, frame_time=0.2, scale=1):
        """
        textures: list of arcade.Texture
        frame_time: seconds per frame
        """
        super().__init__(scale=scale)

        self.textures = textures
        self.texture = textures[0]

        self.frame_time = frame_time
        self.current_frame = 0
        self.time_accumulator = 0

    def update_animation(self, delta_time: float = 1/60):
        """Automatically change frame based on time"""
        self.time_accumulator += delta_time

        if self.time_accumulator >= self.frame_time:
            self.time_accumulator = 0
            self.current_frame += 1

            if self.current_frame >= len(self.textures):
                self.current_frame = 0

            self.texture = self.textures[self.current_frame]
