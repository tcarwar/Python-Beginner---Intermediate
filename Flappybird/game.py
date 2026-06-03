import arcade
from animated import AnimatedTimeSprite
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Flappy Bird"
class Game(arcade.Window):
    def __init__(self, width, height, title):    
        super().__init__(width, height, title)
        self.background=arcade.load_texture("bg.png")
        self.textures=[arcade.load_texture("bird/bluebird-downflap.png"),arcade.load_texture("bird/bluebird-midflap.png"),arcade.load_texture("bird/bluebird-upflap.png")]
        self.bird=Bird(self.textures)
        self.background2=arcade.load_texture("gameover.png")
        self.score=0
        self.sprites=arcade.SpriteList()
        self.sprites.append(self.bird)
        self.pipeslist=arcade.SpriteList()
        self.game=True

    def setup(self):
        self.bird.center_x=100
        self.bird.center_y=300
        self.bird.change_y=0
        self.bird.change_angle=0
        for i in range(6):
            pipe_bottom=Pipes("pipe.png",0.2)
            self.pipeslist.append(pipe_bottom)
            pipe_bottom.change_x=-4
            pipe_bottom.center_y=0
            pipe_bottom.center_x=i*150+800
        for i in range(6):
            pipe_top=Pipes("pipe.png",0.2,angle=180)
            self.pipeslist.append(pipe_top)
            pipe_top.center_y=600
            pipe_top.change_x=-4
            pipe_top.center_x=i*150+800
            
    def on_key_press(self,key,modifiers):
        if key==arcade.key.SPACE:
            self.bird.change_y=5
            self.bird.change_angle=-10
    
    
    def on_draw(self):
        self.clear()
        rect=arcade.Rect(left=0,right=800,top=600,bottom=0,width=800,height=600,x=400,y=300)
        rect2=arcade.Rect(left=0,right=800,top=600,bottom=0,width=300,height=100,x=400,y=300)
        arcade.draw_texture_rect(self.background,rect)
        self.pipeslist.draw()
        self.sprites.draw()
        arcade.draw_text(f"Score={self.score}",x=0,y=400,font_size=22)
        if self.game==False:
           arcade.draw_texture_rect(self.background2,rect2)

    def on_update(self, delta_time):
        self.bird.update_animation()
        self.bird.update()
        for pipe in self.pipeslist:
            pipe.update()
        collision=arcade.check_for_collision_with_list(self.bird,self.pipeslist)
        if len(collision)>0:
            self.bird.stop()
            self.game=False
            for pipe in self.pipeslist:
                pipe.stop()


class Bird(AnimatedTimeSprite):
    def update(self):
        self.center_y+=self.change_y
        self.change_y-=0.2
        self.angle+=self.change_angle
        self.change_angle+=0.2
        if self.angle>45:
            self.angle=45
        
        if self.angle<-45:
            self.angle=45
         
class Pipes(arcade.Sprite):
    def update(self):
        self.center_x+=self.change_x


        if self.center_x<0:
            self.center_x=900
            window.score+=0.5









window = Game(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
window.setup()
arcade.run()