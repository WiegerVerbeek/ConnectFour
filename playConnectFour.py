############################ Import libraries ############################
import sys
import numpy as np
from Classes.ConnectFourClass import ConnectFour
# from ConnectFourClass import ConnectFourPyGame as CFPG

# This is added so the standard PyGame hello message is not printed when running the game
from os import environ
environ['PYGAME_HIDE_SUPPORT_PROMPT'] = '1'
import pygame

# Standard PyGame intialise function
pygame.init()

############################ Game initialisation ############################
# Set screen size
size = width, height = 1320, 1320
screen = pygame.display.set_mode(size)
clock = pygame.time.Clock()

# Background colour
white = (200, 200, 200)
green = (0, 255, 0)
blue = (0, 0, 128)

# Game columns size in pixels
column_width = 100

# Load the gameboard as a background image, set to proper size
board_scale = 0.885
board_size = (board_scale*800, board_scale*700)   # width, height in pixels
board_image = pygame.image.load('Assets/game_board.png').convert_alpha()
board_image = pygame.transform.smoothscale(board_image, board_size)
board_rect = board_image.get_rect(center=(width / 2, height / 2 + 30))

# Fonts for on-screen text (None = PyGame's default font, number = size in pixels)
title_font = pygame.font.SysFont(None, 96)
text_font = pygame.font.SysFont(None, 48)

# Parameters to start game
game = ConnectFour()        # Creates the ConnectFour game objects
game_running = True         # Flag to start PyGame loop



############################ Game functions ############################
# Function to load disc images to proper size, based on current player
def load_disc(currentPlayer = 1, size = (80, 80)):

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
    disc_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 3 - column_width)

    return disc_image, disc_pos



# Function to draw text centred on (x, y)
def display_text(text, x, y, font=text_font, colour=blue):
    text_surface = font.render(text, True, colour)      
    text_rect = text_surface.get_rect(center=(x, y))
    screen.blit(text_surface, text_rect)

# Function to reset game parameters for new round or to start game
def reset_game():
    game.resetGame()                            # Resets the gamegrid in ConnectFour object
    disc_dic = {}                               # Empty dictionary to store loaded discs and images
    currentPlayer = 1                           # Game start with player 1
    new_disc = True                             # Ensures first disc is loaded when game starts

    # Parameters for game win
    game_over = False                           # Round has not finished
    
    return disc_dic, currentPlayer, new_disc, game_over



############################ Game loop ############################
disc_dic, currentPlayer, new_disc, game_over = reset_game()
while game_running:
    
    # Load new disc at top of gameboard
    if new_disc:
        disc_image, disc_pos = load_disc(currentPlayer=currentPlayer)

        # Add new disc and image to disc dictionary
        disc_dic[f'disc_{game.num_moves}'] = {'image': disc_image, 'pos': disc_pos}

        # Initialise new disc
        disc_dropped = False
        move_succes  = False
        new_disc     = False
        disc_column  = 3 
        
    # PyGame event loop. Tracks if keyboard buttons are pressed or mouse is clicked
    for event in pygame.event.get():

        # Exit the game if x button in top right is clicked
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # If keys are pressed down:
        if event.type == pygame.KEYDOWN:
            # Quit out the game if esc is pressed
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()

            # Start a new game if enter is pressed after game round is over, or reset game if r is pressed
            if event.key == pygame.K_r and not game_over or event.key == pygame.K_RETURN and game_over:
                disc_dic, currentPlayer, new_disc, game_over = reset_game()
                continue

            ######################### Player 1 move #########################
            # Only move the disc if it's the turn of player 1
            if currentPlayer == 1:
            # Move the disc left and right by max -3 and +3 columns  
            # Disc can be moved with A and D keys or left and right arrows
                if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                    if disc_column > 0 and not disc_dropped: # If a disc has been dropped it cannot be moved anymore
                        # Select correct column
                        disc_column -= 1
                        # Move the disc image to above selected column
                        disc_pos.x -= column_width

                elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                    if disc_column < 6  and not disc_dropped:
                        disc_column += 1
                        disc_pos.x += column_width

                # If column is selected, drop disc down to lowest available slot in column
                if event.key == pygame.K_RETURN and not disc_dropped:
                    # Try to update gamegrid
                    move_succes = game.updateGamegrid(move = disc_column, currentPlayer = currentPlayer)

        # Outside event loop, check if win conditions are met
        if move_succes and game.num_moves >= 7:
            game.checkWinConditions(move = disc_column, currentPlayer = currentPlayer)


        ######################### Player 2 move #########################
        # Computer move is outside of event loop since no buttons need to be pressed
        if currentPlayer == 2 and not np.any(game.win_conditions):
            move_succes = False
            # Computer keeps trying until it has made a possible move
            while not move_succes:
                move_succes, disc_column = game.getComputerMove()

            if move_succes:
                # Move the disc to correct column
                disc_pos.x += (disc_column -3)*column_width
                # Wait half a second to update for smoother game experience
                pygame.time.wait(500)

                if game.num_moves >= 7:
                    game.checkWinConditions(move = disc_column, currentPlayer = currentPlayer)

        
        # If move possible, update gameboard        
        if move_succes and not game_over:
            print(game.gamegrid) # Print gamegrid to terminal for background check

            # Move disc image down to lowest available slot in selected column
            move_column = game.gamegrid[:, disc_column]
            available_slots = np.where(move_column == 0)
            if len(available_slots[0]) != 0:
                move_row_idx = np.where(move_column == 0)[0][-1] + 1
            else:
                move_row_idx = 0

            # Move disc image down by discrete number of pixels corresponding to gameboard slots
            disc_pos.y += (move_row_idx + 1) *column_width
            disc_dropped = True

            # Change current player if no winner yet
            if not np.any(game.win_conditions):
                currentPlayer = 2 if currentPlayer == 1 else 1
                new_disc = True

        # Stop game round and display win and new game messages
        if np.any(game.win_conditions) and not game_over:
            # Stop game round
            game_over = True

            # Determine win state for display
            win_idx = np.where(game.win_conditions)[0][0]
            win_type = game.win_states[win_idx]

            # Print win message to terminal
            print(f'Game won by player {currentPlayer} with {win_type} win!')
            print('Winning gamegrid:')
            print(game.gamegrid)


    ###################### Load images on the screen #######################                
    # White background colour 
    screen.fill(white)

    # Load gameboard over background
    screen.blit(board_image, board_rect)


    # Load all the disc images currently in play
    for disc in disc_dic.values():
        if 'image' in disc:
            screen.blit(disc['image'], disc['image'].get_rect(center=disc['pos']))

    # Title at the top
    display_text('ConnectFour', width / 2, 80, font=title_font)

    # Subtitle
    display_text('By Wieger Verbeek for S[&]T', width / 2, 140)

    # Game over messages, or whose turn it is
    if game_over:
        display_text(f'Game over! Player {currentPlayer} wins with {win_type} win!', width / 2, 210)
        display_text('Press enter to start new game, press esc to quit game.', width / 2, 270)
    else:
        display_text(f"Player {currentPlayer}'s turn", width / 2, 210)

    # Displays the screen to user
    pygame.display.flip()
