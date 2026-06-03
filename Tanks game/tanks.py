'''
    Objective: To finish the Tanks game: to add artificial intelligence for the red tanks, victory and loss.
    - To revise the commands from the previous lesson
    - To make the red tanks turn off after they have been destroyed
    - To make the green tank turn off after it has been destroyed
    - To make the red tanks move towards the green base
    - To add shooting at the green base
    - To add victory and defeat
    - To draw the lesson’s conclusions
    - To get homework
'''
import arcade
import base
import green
from constants import *
import bullet
import red


class Game(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        # textures
        self.background = arcade.load_texture("background.png")
        # sprites
        self.green = green.Green_Tank(self)
        self.green_base = base.Base("green_base.png", self, (255, 255, 0))
        self.red_base = base.Base("red_base.png", self,(255, 165, 0))
        # sprite lists
        self.projectiles = arcade.SpriteList()
        self.red_tanks = []
        # other attributes
        self.left_pressed = False
        self.right_pressed = False
        self.up_pressed = False
        self.down_pressed = False
        self.run = True
        self.result = 'run'
        # Setting the initial positions of the sprites
        self.setup()

    def setup(self):
        self.green.center_x = 90
        self.green.center_y = 190
        self.green_base.center_x = 165
        self.green_base.center_y = 350
        self.red_base.center_x = 1035
        self.red_base.center_y = 350
        for i in range(1, 4):
            tank = red.Red_Tank(self)
            tank.center_x = 800
            tank.center_y = 200 * i - 50
            self.red_tanks.append(tank)




    def on_draw(self):
        self.clear()
        rect=arcade.Rect(left=0,right=1200,top=700,bottom=0,width=1200,height=700,x=600,y=350)
        arcade.draw_texture_rect(self.background,rect)
        self.green.draw()
        self.projectiles.draw()
        self.green_base.draw()
        self.red_base.draw()
        for tank in self.red_tanks:
            tank.draw()
        if self.result == 'win':
            arcade.draw_text("You Won!!!", 250, SCREEN_HEIGHT/2, (255,255,0), 74)
        elif self.result == 'losing':
            arcade.draw_text("You Lost :(", 250, SCREEN_HEIGHT/2, (255,135,0), 74)


    def update(self, delta_time):
        if self.run:
            red_destroyed = 0
            self.green.update()
            self.projectiles.update()
            self.red_base.update()
            self.green_base.update()
            for tank in self.red_tanks:
                tank.update()
            #for tank in self.red_tanks:
                if tank.shots >= 5:
                    red_destroyed += 1
            if self.green.shots >= 5 or self.green_base.shots >= 10:
                self.run = False
                self.result = 'losing'
            if self.red_base.shots >= 10 and red_destroyed == 3:
                self.run = False
                self.result = 'win'


    def on_key_press(self, key, modifiers):
        if self.green.active:
            if key == arcade.key.LEFT:
                self.green.change_angle = 2.5
                self.left_pressed = True
                self.right_pressed = False
            if key == arcade.key.UP:
                self.green.change_x = 4
                self.green.change_y = 4
                self.up_pressed = True
                self.down_pressed = False

            if key == arcade.key.DOWN:
                self.green.change_x = -3
                self.green.change_y = -3
                self.up_pressed = False
                self.down_pressed = True

            if key == arcade.key.RIGHT:
                self.green.change_angle = -2.5
                self.left_pressed = False
                self.right_pressed = True
            
            if key == arcade.key.SPACE:
                shell = bullet.Bullet("green_bullet.png", self.green, 1)
                self.projectiles.append(shell)
            

    def on_key_release(self, key, modifiers):
        if key == arcade.key.LEFT and not self.right_pressed:
            self.green.change_angle = 0
        if key == arcade.key.RIGHT and not self.left_pressed:
            self.green.change_angle = 0
        if key == arcade.key.UP and not self.down_pressed:
                self.green.change_x = 0
                self.green.change_y = 0
        if key == arcade.key.DOWN and not self.up_pressed:
            self.green.change_x = 0
            self.green.change_y = 0


window = Game(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
arcade.run()
