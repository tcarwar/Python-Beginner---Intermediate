import arcade



class Game(arcade.Window):
    def __init__(self,width,height,title):
        super().__init__(width,height,title)


    def on_draw(self):
        self.clear((255,255,255))
        arcade.draw_circle_filled(center_x=300,center_y=300,radius=250,color=arcade.color.YELLOW_ORANGE)
        arcade.draw_circle_filled(center_x=175,center_y=350,radius=50,color=arcade.color.WHITE)
        arcade.draw_circle_filled(center_x=425,center_y=350,radius=50,color=arcade.color.WHITE)
        arcade.draw_circle_filled(center_x=425,center_y=350,radius=35,color=arcade.color.BLACK)
        arcade.draw_circle_filled(center_x=175,center_y=350,radius=35,color=arcade.color.BLACK)
        #arcade.draw_arc_filled(center_x=300,center_y=200,width=250,height=100,color=arcade.color.BLACK,start_angle=180,end_angle=360)
        #arcade.draw_line(start_x=300,start_y=200,end_x=450,end_y=50,color=arcade.color.BLACK)
        arcade.draw_arc_filled(center_x=300,center_y=200,width=125,height=75,color=arcade.color.RED,start_angle=180,end_angle=360)
window=Game(600,600,'ping pong')

arcade.run()