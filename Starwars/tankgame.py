import arcade
import math
import time

SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 700
SCREEN_TITLE = "Arcade Tanks"

class Game(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)

        self.bg=arcade.load_texture("background.png")
        self.sprites=arcade.SpriteList()
        self.greentank=Greentank("green.png",scale=0.2)
        self.greentank.part_x=0
        self.greentank.part_y=0
        self.sprites.append(self.greentank)
        self.left_pressed=False
        self.right_pressed=False
        self.up_pressed=False
        self.down_pressed=False
        self.ammo=arcade.SpriteList()




        self.setup() 
    def setup(self):
        self.greentank.center_x=90
        self.greentank.center_y=190
        self.greentank.active=True
        

    def on_draw(self):
        self.clear((255,255,255))
        rect=arcade.Rect(left=0,right=1200,top=700,bottom=0,width=1200,height=700,x=600,y=350)
        arcade.draw_texture_rect(self.bg,rect)
        self.sprites.draw()
        self.ammo.draw()







    def on_update(self, delta_time):
        self.greentank.update()     
        for bullet in self.ammo:
            bullet.update()    






    def on_key_press(self, key, modifiers):
        if key == arcade.key.LEFT and not self.right_pressed:
            self.greentank.change_angle = 2.5  # was 2.5

        if key == arcade.key.RIGHT and not self.left_pressed:
            self.greentank.change_angle = -2.5   # was -2.5

        if key == arcade.key.UP and not self.down_pressed:
            self.greentank.change_x = 4   # speed scalar only
            # remove change_y entirely
            self.up_pressed = True

        if key == arcade.key.DOWN and not self.up_pressed:
            self.greentank.change_x = -3  # negative = reverse
            # remove change_y entirely
        if key == arcade.key.SPACE:
            bullet=Bullet("green_bullet.png",0.1)
            bullet.center_x=self.greentank.center_x
            bullet.center_y=self.greentank.center_y
            bullet.angle=self.greentank.angle
            bullet.change_x=12*self.greentank.part_x
            bullet.change_y=12*self.greentank.part_y
            self.ammo.append(bullet)
    
    
    
    
    
    
    
    
    def on_key_release(self, key, modifiers):
        if key == arcade.key.LEFT and not self.right_pressed:
            self.greentank.change_angle=0

        if key == arcade.key.RIGHT and not self.left_pressed:
            self.greentank.change_angle=0
        
        if key == arcade.key.UP and not self.down_pressed:
            self.greentank.change_x=0
            self.greentank.change_y=0
        if key == arcade.key.DOWN and not self.up_pressed:
            self.greentank.change_x=0
            self.greentank.change_y=0

class Greentank(arcade.Sprite):
    def update(self):
        if self.active:
            self.angle -= self.change_angle
            self.part_x = math.cos(math.radians(self.angle))
            self.part_y = math.sin(math.radians(self.angle))
            self.center_x += self.part_x * self.change_x  # change_x = speed
            self.center_y += self.part_y * self.change_x  # both axes use change_x


class Redtank(arcade.Sprite):
    pass





class Bullet(arcade.Sprite):
    def update(self):
        self.center_x+=self.change_x
        self.center_y+=self.change_y
        if self.center_x>1200:
            self.kill
        if self.center_y>700:
            self.kill

window = Game(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
arcade.run()