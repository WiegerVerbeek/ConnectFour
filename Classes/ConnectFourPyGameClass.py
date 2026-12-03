############################## PyGame #############################
# This is added so the standard PyGame hello message is not printed when running the game
from os import environ
environ['PYGAME_HIDE_SUPPORT_PROMPT'] = '1'
import pygame

# Standard PyGame intialise function
pygame.init()

class ConnectFourPyGame():
    def __init__(self):
        self.size = width, height = 1320, 1320
        self.screen = pygame.display.set_mode(self.size)
        self.clock = pygame.time.Clock()

        # Background colour
        self.white = (200, 200, 200)
        self.green = (0, 255, 0)
        self.blue = (0, 0, 128)

        # Game columns size in pixels
        self.column_width = 100

        # Load the gameboard as a background image, set to proper size
        self.board_scale = 0.885
        self.board_size = (self.board_scale*800, self.board_scale*700)   # width, height in pixels
        self.board_image = pygame.image.load('Assets/game_board.png').convert_alpha()
        self.board_image = pygame.transform.smoothscale(self.board_image, self.board_size)
        self.board_rect = self.board_image.get_rect(center=(width / 2, height / 2 + 30))

        # Fonts for on-screen text (None = PyGame's default font, number = size in pixels)
        self.title_font = pygame.font.SysFont(None, 96)
        self.text_font = pygame.font.SysFont(None, 48)

        # Current player
        self.currentPlayer = 1


    def load_disc(self, currentPlayer = 1, size = (80, 80)):

        # Player 1 has red discs
        if currentPlayer == 1:
            disc = 'red'

        # Player 2 has yellow discs
        elif currentPlayer == 2:
            disc = 'yellow'

        # Load the image png
        disc_image = pygame.image.load(f'Assets\{disc}_disc.png')  

        # Scale the image to desired size  
        disc_image = pygame.transform.smoothscale(disc_image, size)

        # Starting position for newly loaded discs is just above the gameboard, at the center of the screen
        disc_pos = pygame.Vector2(self.screen.get_width() / 2, self.screen.get_height() / 3 - self.column_width)

        return disc_image, disc_pos


    def display_text(self, text, x, y):
        text_surface = self.font.render(text, True, self.blue)      
        text_rect = text_surface.get_rect(center=(x, y))
        self.screen.blit(text_surface, text_rect)

    def reset_game(self):
        self.disc_dic = {}                               # Empty dictionary to store loaded discs and images
        self.currentPlayer = 1                           # Game start with player 1
        self.new_disc = True                             # Ensures first disc is loaded when game starts
    
        # Parameters for game win
        self.game_over = False                           # Round has not finished
