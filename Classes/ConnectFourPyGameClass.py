############################## imports #############################
import numpy as np
from Classes.ConnectFourClass import ConnectFour

# This is added so the standard PyGame hello message is not printed when running the game
from os import environ
environ['PYGAME_HIDE_SUPPORT_PROMPT'] = '1'
import pygame

# Standard PyGame intialise function
pygame.init()

class ConnectFourPyGame():
    def __init__(self):
        # Set screen size of game interface
        self.width, self. height = 1320, 1320
        self.size = self.width, self.height 
        self.screen = pygame.display.set_mode(self.size)

        # Initialise PyGame clock 
        self.clock = pygame.time.Clock()

        # Set up PyGame colours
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
        self.board_rect = self.board_image.get_rect(center=(self.width / 2, self.height / 2 + 30))

        # Fonts for PyGame screen text
        self.title_font = pygame.font.SysFont(None, 96)
        self.text_font = pygame.font.SysFont(None, 48)

        # Current player
        self.currentPlayer = 1

        # Flag to determine if round is over
        self.game_over = False

        # Flag to determine if game is a draw
        self.draw = False

        # Dictionary to store loaded discs
        self.disc_dic = {}

        # Flag to start PyGame loop
        self.game_running = True

        # Flag to load new disc
        self.new_disc = True


    # Function to load disc images to proper size, based on current player
    def load_disc(self, size = (80, 80)):

        # Player 1 has red discs
        if self.currentPlayer == 1:
            disc = 'red'

        # Player 2 has yellow discs
        elif self.currentPlayer == 2:
            disc = 'yellow'

        # Load the image png
        disc_image = pygame.image.load(f'Assets\{disc}_disc.png')  

        # Scale the image to desired size  
        disc_image = pygame.transform.smoothscale(disc_image, size)

        # Starting position for newly loaded discs is just above the gameboard, at the center of the screen
        disc_pos = pygame.Vector2(self.screen.get_width() / 2, self.screen.get_height() / 3 - self.column_width)

        return disc_image, disc_pos


    # Function to display text to PyGame screen
    def display_text(self, text, x, y, title=False):
        font = self.title_font if title else self.text_font
        text_surface = font.render(text, True, self.blue)      
        text_rect = text_surface.get_rect(center=(x, y))
        self.screen.blit(text_surface, text_rect)


    # Function to reset PyGame game
    def reset_game(self):
        self.disc_dic = {}                               # Empty dictionary to store loaded discs and images
        self.currentPlayer = 1                           # Game start with player 1
        self.new_disc = True                             # Ensures first disc is loaded when game starts
    
        # Parameters for game win
        self.game_over = False                           # Round has not finished
        self.draw = False


    # Function to load images onto PyGame screen
    def load_assets(self, game = ConnectFour()):
        # White background colour 
        self.screen.fill(self.white)
    
        # Load gameboard over background
        self.screen.blit(self.board_image, self.board_rect)
    
    
        # Load all the disc images currently in play
        for disc in self.disc_dic.values():
            if 'image' in disc:
                self.screen.blit(disc['image'], disc['image'].get_rect(center=disc['pos']))
    
        # Title at the top
        self.display_text('ConnectFour', self.width / 2, 80, title=True)
    
        # Subtitle
        self.display_text('By Wieger Verbeek for S[&]T', self.width / 2, 140)
    
        # Game over messages, or whose turn it is
        if self.game_over and not self.draw:
            win_idx = np.where(game.win_conditions)[0][0]
            win_type = game.win_states[win_idx]
            self.display_text(f'Game over! Player {self.currentPlayer} wins with {win_type} win!', self.width / 2, 210)
            self.display_text('Press enter to start new game, press esc to quit game.', self.width / 2, 270)

        elif self.draw:
            self.display_text('Game over! No more moves are possible so the game is a draw.', self.width / 2, 210)
            self.display_text('Press enter to start new game, press esc to quit game.', self.width / 2, 270)
        else:
            self.display_text(f"Player {self.currentPlayer}'s turn", self.width / 2, 210)
