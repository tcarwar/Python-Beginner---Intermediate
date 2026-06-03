import arcade
import os
import random
import time

#  setting the width, the height and the title of the window
SCREEN_WIDTH = 248
SCREEN_HEIGHT = 248
SCREEN_TITLE = "Memory game"

#  setting the size of the card
CELL_WIDTH = 62
CELL_HEIGHT = 62

#  setting the size of the field
ROW_COUNT = 4
COLUMN_COUNT = 4
# setting the duration for which the cards remain face up
CARDS_SHOW_TIME = 2

#  the card class
class Card(arcade.Sprite):
    def __init__(self, filename, center_x, center_y):
        super().__init__(filename, 0.9)
        self.center_x = center_x
        self.center_y = center_y
        self.hide()

    # the method that turns the card face up
    def show(self):
        self.alpha = 255

    # the method that turns the card face down
    def hide(self):
        self.alpha = 0


class MyGame(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        self.bg = arcade.load_texture('images/closed.png')
        self.cards = arcade.SpriteList()
        # the first face up card of the pair
        self.card_1 = None
        # the second face up card of the pair
        self.card_2 = None
        self.show_time = time.time()
        self.score = 0
        self.sound_background = arcade.load_sound('music/background.mp3')
        #self.sound_background.play(0.3, 0)
        self.sound_open = arcade.load_sound('music/open.mp3')
        self.sound_wrong = arcade.load_sound('music/wrong.mp3')









    def setup(self):
        images = os.listdir('images') # creating a list with the names of the image files
        images.remove('closed.png') # removing the image of a blank card from the list
        images += images # adding the copies of the images to the list, because each card should have a pair

        # arranging the cards in a random order
        for y in range(ROW_COUNT):
            for x in range(COLUMN_COUNT):
                image = images[4*y + x]
                center_x = x * CELL_WIDTH + CELL_WIDTH / 2
                center_y = y * CELL_HEIGHT + CELL_HEIGHT / 2

                card = Card(f'images/{image}', center_x, center_y)
                self.cards.append(card)

    # drawing
    def on_draw(self):
        arcade.set_background_color(arcade.color.WHITE)
    
         # Drawing the blank cards using the direct LRWH method
        for y in range(ROW_COUNT):
            for x in range(COLUMN_COUNT):
                # Calculate center position
                cx = x * CELL_WIDTH + CELL_WIDTH / 2
                cy = y * CELL_HEIGHT + CELL_HEIGHT / 2
                
                # Explicitly define the Rect using keywords to avoid the TypeError
                rect = arcade.Rect(
                    x=cx, 
                    y=cy, 
                    width=CELL_WIDTH, 
                    height=CELL_HEIGHT,
                    left=cx-CELL_WIDTH/2,
                    right=cx+CELL_WIDTH/2,
                    bottom=cy-CELL_HEIGHT/2,
                    top=cy+CELL_HEIGHT/2
                )
                
                arcade.draw_texture_rect(texture=self.bg, rect=rect)
        arcade.draw_text(f"Score={self.score}",x=0, y=230,font_size=14,color=arcade.color.RED)
        


        #  drawing the cards with the images
        self.cards.draw()
        if self.score == 7:
            arcade.draw_text('You Lost!', 10, SCREEN_HEIGHT / 2, arcade.color.RED, 40)

    def on_update(self, delta_time):
        if self.card_1 != self.card_2 and self.card_2 != self.card_1:
            if time.time() - self.show_time < CARDS_SHOW_TIME:
                arcade.play_sound(self.sound_wrong)
                self.card_1= None
                self.card_2= None


    def on_mouse_press(self, x, y, button, modifiers):
        # the card that has been clicked on
        for card in self.cards:
            if card.left < x < card.right and card.bottom < y < card.top and card.alpha != 255:
                # if we haven't turned the first card face up yet
                if self.card_1 == None:
                    card.show()
                    # saving the first card of the pair
                    self.card_1 = card
                # if the first card is face up, and the second one is not
                elif self.card_2 == None:
                    card.show()
                    self.card_2 = card
                    # noting the time when the card was turned face up
                    self.show_time = time.time()

                    if self.card_1.texture == self.card_2.texture:
                        self.card_1 =None
                        self.card_2 =None
                        self.score += 1

window = MyGame(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
window.setup()
arcade.run()


