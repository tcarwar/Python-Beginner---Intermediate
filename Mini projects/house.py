import arcade

class House(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)

    def on_draw(self):
        self.clear(arcade.color.LIGHT_SKY_BLUE)
        arcade.draw_circle_filled(center_x=300,center_y=100,radius=200,color=arcade.color.WHITE)
        arcade.draw_circle_filled(center_x=300,center_y=300,radius=150,color=arcade.color.WHITE)
        arcade.draw_circle_filled(center_x=300,center_y=500,radius=100,color=arcade.color.WHITE)
        arcade.draw_circle_filled(center_x=245,center_y=510,radius=12,color=arcade.color.BLACK)
        arcade.draw_circle_filled(center_x=355,center_y=510,radius=12,color=arcade.color.BLACK)
        arcade.draw_circle_filled(center_x=300,center_y=500,radius=25,color=arcade.color.ORANGE)
        arcade.draw_circle_filled(center_x=250,center_y=470,radius=12,color=arcade.color.BLACK)
        arcade.draw_circle_filled(center_x=270,center_y=455,radius=12,color=arcade.color.BLACK)
        arcade.draw_circle_filled(center_x=295,center_y=450,radius=12,color=arcade.color.BLACK)
        arcade.draw_circle_filled(center_x=350,center_y=470,radius=12,color=arcade.color.BLACK)
        arcade.draw_circle_filled(center_x=330,center_y=455,radius=12,color=arcade.color.BLACK)
        arcade.draw_circle_filled(center_x=305,center_y=450,radius=12,color=arcade.color.BLACK)

window = House(600, 600, "House")
arcade.run()
#snowman 