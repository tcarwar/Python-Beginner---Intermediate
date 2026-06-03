import arcade
from animatedsprite import AnimatedTimeSprite
# setting the constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Dino game"


# класс с игрой
class MyGame(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        self.background=arcade.load_texture("desert.png")
        self.sprites=arcade.SpriteList()
        self.cactus=Cactus("cactus2.png",0.7)
        self.background2=arcade.load_texture("desertGO.png")
        self.sprites.append(self.cactus)
        self.score=0
        self.dino_textures=[]
        self.dino_textures.append(arcade.load_texture("dino1.png"))
        self.dino_textures.append(arcade.load_texture("dino2.png"))
        self.dino_textures.append(arcade.load_texture("dino3.png"))
        self.dino=Dino(self.dino_textures,scale=0.6,frame_time=0.1)
        self.sprites.append(self.dino)
        self.jumping=False
        self.game=True
    # initial values
    def setup(self):
        self.cactus.center_x=700
        self.cactus.center_y=200
        self.cactus.speed_x=-4
        self.dino.center_x=100
        self.dino.center_y=200
        self.dino.speed_y=0
    # drawing
    def on_draw(self):
        self.clear()
        arcade.set_background_color(arcade.color.AMAZON)
        rect=arcade.Rect(left=0,right=800,top=600,bottom=0,width=800,height=600,x=400,y=300)
        arcade.draw_texture_rect(self.background,rect)
        self.sprites.draw()
        arcade.draw_text(f"Score={self.score}",x=0,y=400,font_size=22)
        if self.game==False:
            arcade.draw_texture_rect(self.background2,rect)

            
    
    
    
    
    # game logic
    def on_update(self, delta_time):
        self.cactus.update()
        self.dino.update_animation()
        self.dino.update()
        if arcade.check_for_collision(self.dino,self.cactus):
            self.game=False
    # pressing the key
    def on_key_press(self, key, modifiers):
        if key==arcade.key.SPACE and self.jumping==False:  
            self.jumping=True
            self.dino.speed_y=10

    # releasing the key
    def on_key_release(self, key, modifiers):
        pass

    
class Dino(AnimatedTimeSprite):
    def update(self):
        self.center_y+=self.speed_y
        self.speed_y-=0.3
        if self.center_y<200:
            self.center_y=200
            window.jumping=False

class Cactus(arcade.Sprite):
    def update(self):
        
        self.center_x+=self.speed_x
        if self.center_x<0:
            self.center_x=700
            window.score+=1
window=MyGame(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
window.setup()
arcade.run()
