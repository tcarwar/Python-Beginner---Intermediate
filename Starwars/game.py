import arcade
import random

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Star Wars"

class Game(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        self.background=arcade.load_texture("background.jpg")
        self.spaceship=Spaceship("falcon.png",0.3)
        self.sprites=arcade.SpriteList()
        self.sprites.append(self.spaceship)
        self.score=0
        self.lasers=arcade.SpriteList()
        self.sound=arcade.load_sound("laser.wav")
        self.background2=arcade.load_texture("win.png")
        self.background3=arcade.load_texture("lost.jpg")
        self.enemies=arcade.SpriteList()
        self.meteorites=arcade.SpriteList()
        self.game=True
        self.game_win=False


    def on_mouse_motion(self, x, y, dx, dy):
        self.spaceship.center_x=x



    def setup(self):
        self.spaceship.center_x=400
        self.spaceship.center_y=100
        for i in range (50):
            enemy=Enemies("TieFighter.png",0.2)
            enemy.angle=90
            enemy.change_y=-1
            enemy.center_y=600+i*50
            enemy.center_x=random.randint(0,800)
            self.enemies.append(enemy)
        for i in range (3):
            meteorite=Meteor("meteor.png",random.uniform(0.3,0.7))
            meteorite.change_y=-6
            meteorite.center_y=random.randint(600,1800)
            meteorite.center_x=random.randint(0,800)
            self.meteorites.append(meteorite)

    def on_key_press(self,key,modifiers):
        if key==arcade.key.SPACE:
            laser=Laser("laser.png",0.5)
            arcade.play_sound(self.sound)
            laser.center_x=self.spaceship.center_x
            laser.bottom=self.spaceship.top
            laser.change_y=5
            self.lasers.append(laser)
            

    def on_draw(self):
        self.clear((255,255,255))
        rect=arcade.Rect(left=0,right=800,top=600,bottom=0,width=800,height=600,x=400,y=300)
        arcade.draw_texture_rect(self.background,rect)
        arcade.draw_text(f"Kills={self.score}",x=0,y=400,font_size=22)
        self.lasers.draw()
        self.sprites.draw()
        self.enemies.draw()
        self.meteorites.draw()
        if self.game==False:
            arcade.draw_texture_rect(self.background3,rect)
        if self.game_win==True:
            arcade.draw_texture_rect(self.background2,rect)
        

    def on_update(self, delta_time):
        for laser in self.lasers:
            laser.update()
            collisions=arcade.check_for_collision_with_list(laser,self.enemies)
            if collisions:
                laser.kill()
                for object in collisions:
                    object.kill()
                    self.score+=1
            if len(self.enemies) == 0:
                self.game_win=True
        for enemy in self.enemies:
            enemy.update()
        for meteorite in self.meteorites:
            meteorite.update()
        collision=arcade.check_for_collision_with_list(self.spaceship,self.meteorites)
        if collision:
            self.game=False
        


    
class Laser(arcade.Sprite):
    def update(self):
        self.center_y+=self.change_y
        if self.center_y>600:
            self.kill()
        


class Enemies(arcade.Sprite):
    def update(self):
        self.center_y+=self.change_y
        if self.center_y<0:
            self.kill

        

class Meteor(arcade.Sprite):
    def update(self):
        self.center_y+=self.change_y
        if self.center_y<0:
            self.center_y=random.randint(800,1800)

class Spaceship(arcade.Sprite):
    pass


window = Game(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
window.setup()
arcade.run()