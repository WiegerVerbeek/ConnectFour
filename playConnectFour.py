############################ Import libraries ############################
import sys
import numpy as np
from Classes.ConnectFourClass import ConnectFour
from Classes.ConnectFourPyGameClass import ConnectFourPyGame

# This is added so the standard PyGame hello message is not printed when running the game
from os import environ
environ['PYGAME_HIDE_SUPPORT_PROMPT'] = '1'
import pygame

# Standard PyGame intialise function
pygame.init()

# Parameters to start game
game = ConnectFour()  
CFPG = ConnectFourPyGame()      # Creates the ConnectFour game objects


############################ Game loop ############################
while CFPG.game_running:
    
    # Load new disc at top of gameboard
    if CFPG.new_disc:
        disc_image, disc_pos = CFPG.load_disc()

        # Add new disc and image to disc dictionary
        CFPG.disc_dic[f'disc_{game.num_moves}'] = {'image': disc_image, 'pos': disc_pos}

        # Initialise new disc
        disc_dropped = False
        move_succes  = False
        CFPG.new_disc     = False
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
            if event.key == pygame.K_r and not CFPG.game_over or event.key == pygame.K_RETURN and CFPG.game_over:
                CFPG.reset_game()
                game.resetGame()
                continue

            ######################### Player 1 move #########################
            # Only move the disc if it's the turn of player 1
            if CFPG.currentPlayer == 1:
            # Move the disc left and right by max -3 and +3 columns  
            # Disc can be moved with A and D keys or left and right arrows
                if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                    if disc_column > 0 and not disc_dropped: # If a disc has been dropped it cannot be moved anymore
                        # Select correct column
                        disc_column -= 1
                        # Move the disc image to above selected column
                        disc_pos.x -= CFPG.column_width

                elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                    if disc_column < 6  and not disc_dropped:
                        disc_column += 1
                        disc_pos.x += CFPG.column_width

                # If column is selected, drop disc down to lowest available slot in column
                if event.key == pygame.K_RETURN and not disc_dropped:
                    # Try to update gamegrid
                    move_succes = game.updateGamegrid(move = disc_column)

        # Outside event loop, check if win conditions are met
        if move_succes and game.num_moves >= 7:
            game.checkWinConditions(move = disc_column)


        ######################### Player 2 move #########################
        # Computer move is outside of event loop since no buttons need to be pressed
        if CFPG.currentPlayer == 2 and not np.any(game.win_conditions):
            move_succes = False
            # Computer keeps trying until it has made a possible move
            while not move_succes:
                move_succes, disc_column = game.getComputerMove()

            if move_succes:
                # Move the disc to correct column
                disc_pos.x += (disc_column -3)*CFPG.column_width
                # Wait half a second to update for smoother game experience
                pygame.time.wait(500)

                if game.num_moves >= 7:
                    game.checkWinConditions(move = disc_column)

        
        # If move possible, update gameboard        
        if move_succes and not CFPG.game_over:
            print(game.gamegrid) # Print gamegrid to terminal for background check

            # Move disc image down to lowest available slot in selected column
            move_column = game.gamegrid[:, disc_column]
            available_slots = np.where(move_column == 0)
            if len(available_slots[0]) != 0:
                move_row_idx = np.where(move_column == 0)[0][-1] + 1
            else:
                move_row_idx = 0

            # Move disc image down by discrete number of pixels corresponding to gameboard slots
            disc_pos.y += (move_row_idx + 1)*CFPG.column_width
            disc_dropped = True

            # Change current player if no winner yet
            if not np.any(game.win_conditions):
                game.currentPlayer = 2 if game.currentPlayer == 1 else 1
                CFPG.currentPlayer = 2 if CFPG.currentPlayer == 1 else 1
                CFPG.new_disc = True

        # Stop game round and display win message
        if np.any(game.win_conditions) and not CFPG.game_over:
            # Stop game round
            CFPG.game_over = True

            # Determine win state for display
            win_idx = np.where(game.win_conditions)[0][0]
            win_type = game.win_states[win_idx]

            # Print win message to terminal
            print(f'Game won by player {CFPG.currentPlayer} with {win_type} win!')
            print('Winning gamegrid:')
            print(game.gamegrid)

        if game.num_moves == 42:
            print('No more moves possible, game is a draw!')
            print(game.gamegrid)
            CFPG.draw = True
            CFPG.game_over = True


    ###################### Load images on the screen #######################                
    CFPG.load_assets(game)

    # Displays the screen to user
    pygame.display.flip()
