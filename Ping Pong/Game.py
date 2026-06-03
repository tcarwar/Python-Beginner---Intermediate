import arcade
import random


class Pingpong(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        self.sprites=arcade.SpriteList()
        self.paddle=Paddle("paddle_scratch-removebg-preview.png",0.4)
        self.paddle.center_x=300
        self.paddle.center_y=50
        self.sprites.append(self.paddle)
        self.ball=Ball("ball_scratch-removebg-preview.png",0.3)
        self.ball.center_x=300
        self.ball.center_y=500
        self.ball.speed_x=5
        self.ball.speed_y=-6
        self.sprites.append(self.ball)
        self.score=0
        self.game=True


    
    def on_draw(self):
       self.clear(arcade.color.FRENCH_BEIGE)
       if self.game==True:
    
            self.sprites.draw()
            arcade.draw_text(text=f"Score: {self.score}",x=0,y=300,font_size=20)
        
       else:
           #draw game over text with big letters
            arcade.draw_text(text=f"Game Over",x=150,y=300,font_size=50)

    def on_update(self, delta_time):
        self.ball.update()
    
        if arcade.check_for_collision(self.paddle, self.ball):

            # Calculate hit position (-1 to 1)
            hit_pos = (self.ball.center_x - self.paddle.center_x) / (self.paddle.width / 2)

            # Set new horizontal speed based on hit position
            self.ball.speed_x = hit_pos * 7

            # Always bounce upward
            self.ball.speed_y = abs(self.ball.speed_y)

            # Slightly increase speed each hit
            self.ball.speed_y += 0.5

            # Small randomness
            self.ball.speed_x += random.uniform(-1, 1)

            self.score += 1

            
    
    def on_mouse_motion(self, x, y, dx, dy):
        self.paddle.center_x=x
    
        


class Paddle(arcade.Sprite):
    pass

class Ball(arcade.Sprite):
    
    def update(self):
        self.center_y+=self.speed_y
        self.center_x+=self.speed_x
        if self.bottom<0:
            self.speed_y=0
            self.speed_x=0
            window.game=False


        if self.top>600:
            self.speed_y=-self.speed_y

        if self.left<0 or self.right>600:
            self.speed_x=-self.speed_x

window = Pingpong(600, 600, "Ping Pong")
arcade.run()