import arcade
import random
# setting the constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Racing Game"
#update the score

# game class
class MyGame(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        self.background=arcade.load_texture("background.jpg")
        self.audi=Audi("Audi.png",0.5)
        self.enemy_car=Enemy_car("car.png",0.5)
        self.sprites=arcade.SpriteList()
        self.sprites.append(self.audi)
        self.audi.accelerator=0
        self.audi.speed_x=0
        self.audi.speed_y=0
        self.audi.center_x=400
        self.audi.center_y=150
        self.sprites.append(self.enemy_car)
        self.enemy_car.speed_x=0
        self.enemy_car.speed_y=-2
        self.enemy_car.center_y=500
        self.enemy_car.center_x=400
        self.enemy_car.angle=180
        self.score=0
        self.game=True
    # initial values
    def setup(self):
        pass

    # drawing
    def on_draw(self):
        if self.game==True:
            self.clear()
            rect=arcade.Rect(left=0,right=800,top=600,bottom=0,width=800,height=1000,x=400,y=300)
            arcade.draw_texture_rect(self.background,rect,angle=90)
            self.sprites.draw()
            arcade.draw_text(text=f"Score: {self.score}",x=20,y=300,font_size=20)
        else:
            self.clear()
            rect=arcade.Rect(left=0,right=800,top=600,bottom=0,width=800,height=1000,x=400,y=300)
            arcade.draw_texture_rect(self.background,rect,angle=90)
            arcade.draw_text(text=f"Game Over",x=250,y=300,font_size=75,color=arcade.color.RED)
    # game logic
    def on_update(self, delta_time):
        self.audi.update()
        self.enemy_car.update()
        if arcade.check_for_collision(self.audi,self.enemy_car):
            self.game=False
            
    
        
        


    # pressing the key
    def on_key_press(self, key, modifiers):
        if key==arcade.key.D:
            self.audi.speed_x=0.2
            self.audi.accelerator=0.05
            self.audi.change_angle=5
        if key==arcade.key.A:
            self.audi.speed_x=-0.2
            self.audi.accelerator=-0.05
            self.audi.change_angle=-5
        if key==arcade.key.W:
            self.audi.speed_y=2
        if key==arcade.key.S:
            self.audi.speed_y=-2
    # releasing the key
    def on_key_release(self, key, modifiers):
        if key==arcade.key.D:
            self.audi.speed_x=0
            self.audi.accelerator=0
            self.audi.change_angle=0
            self.audi.angle=0
        if key==arcade.key.A:
            self.audi.speed_x=0
            self.audi.accelerator=0
            self.audi.change_angle=0
            self.audi.angle=0
        if key==arcade.key.W:
            self.audi.speed_y=0

        if key==arcade.key.S:
            self.audi.speed_y=0
        


class Enemy_car(arcade.Sprite):
    def update(self):
        self.positions=[400,285,505,612]
        self.center_x+=self.speed_x
        self.center_y+=self.speed_y
        if self.center_y<0:
            self.center_y=500
            self.center_x=random.choice(self.positions)
            window.score+=1


class Audi(arcade.Sprite):
    def update(self):
        self.center_x+=self.speed_x
        self.center_y+=self.speed_y
        self.speed_x+=self.accelerator
        self.angle+=self.change_angle
        if self.angle<-10:
            self.angle=-10
        if self.angle>10:
            self.angle=10
        if self.center_x>688:
            self.center_x=688
        if self.center_x<220:
            self.center_x=220
        if self.center_y>398:
            self.center_y=398
        if self.center_y<145:
            self.center_y=145
#boundary for up and down

window = MyGame(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
window.setup()
arcade.run()
