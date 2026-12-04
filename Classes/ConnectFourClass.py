import numpy as np
import random


class ConnectFour():
    def __init__(self):
        # Initialise empty gamegrid
        self.gamegrid = np.zeros((6,7), dtype=int)

        # Initialise number of moves made in the game
        self.num_moves = 0

        # Define win states, and set initial win condtions to False
        self.win_states = ['horizontal', 'vertical', 'diagonal']
        self.win_conditions = [False, False, False]

        # Set current player of the game
        self.currentPlayer = 1


    # Function to add move to gamegrid. Move selects which column the move is made in
    def updateGamegrid(self, move = int):

        if 0 <= move <= 6:
            # Select column where move is made
            move_column = self.gamegrid[:, move]

            # Find the indeces of available slots in column (values of 0)
            available_slots = np.where(move_column == 0)

            # If there are available slots, place the move in the lowest one
            if len(available_slots[0]) != 0:
                self.gamegrid[available_slots[0][-1], move] = self.currentPlayer
                print(f'Move made by player {self.currentPlayer} in column {move + 1}')

                # If succesful move made, return succes
                self.num_moves += 1
                return True

            # If column is full no move is possible
            else:
                print('Move not possible, select different column')
                # If no move made, return False
                return False

        else:
            print('Please select an integer number between 1 and 7')
            return False


    # Reset game for replay
    def resetGame(self):
        self.gamegrid = np.zeros((6,7), dtype=int)
        self.num_moves = 0
        self.win_conditions = [False, False, False]
        self.currentPlayer = 1


    # Function to get player move
    def getPlayerMove(self):
        try:
            move = input('Select column to make move in: ') 
            if 1 <= int(move) <= 7:
                        move_succes = self.updateGamegrid(int(move) -1)
            
            else: 
                print('Please select an integer number between 1 and 7')
                move_succes = False

        except: 
            print('Please select an integer number between 1 and 7')
            move_succes = False

        
        if move_succes:
            return True, int(move) -1
        
        else:
            return False, None  
        

    # Function to make a random move
    def makeRandomMove(self):

        # Select random column
        rand_column = np.random.randint(0, 7)

        # Make move in the selected column
        move_succes = self.updateGamegrid(rand_column)
        if move_succes:
            return True, rand_column

        else:
            return False, None

        
    # Function to make computer move based on difficulty setting
    def getComputerMove(self, difficulty = 'easy'):

        # Easy difficulty: computer makes random moves
        if difficulty == 'easy':
            move_success, move = self.makeRandomMove()
            return move_success, move

        # Medium difficulty: computer picks column with most available slots, with small chance of making a random move
        if difficulty == 'medium':

            # Set chance to make random move
            rand_move_chance = 0.33

            # Get a random number between 0 and 1
            rand_number = random.uniform(0, 1)

            # Make random move 
            if rand_number < rand_move_chance:
                move_success, move = self.makeRandomMove()
                return move_success, move

            else:
            # Find column with most available slots --> least number of nonzero elements
                min_nonzeros = 6
                for i in range(7):
                    column = self.gamegrid[:, i]
                    num_nonzeros = np.count_nonzero(column)
                    if num_nonzeros < min_nonzeros:
                        min_nonzeros = num_nonzeros
                        move_column = i

                # Make move in column with most available slots        
                self.updateGamegrid(move=move_column)
                return True, move_column
                


    def checkWinConditions(self, move = int):

        # Get index of most recent move
        move_column = self.gamegrid[:, move]
        available_slots = np.where(move_column == 0)
        if len(available_slots[0]) != 0:
            move_row_idx = np.where(move_column == 0)[0][-1] + 1

        # If no available slot, the move was made in the top row
        else:
            move_row_idx = 0

        # Determine win state for current player
        win_state = self.currentPlayer*np.ones(4, dtype=int)

        ################### Horizontal ####################
        # Check if move made horizontal win in move row
        move_row = self.gamegrid[move_row_idx]

        # Check if there are 4 consecutive entries of the currentPlayer number
        for i in range(4):
            if np.array_equal(move_row[i:i+4], win_state):
                self.win_conditions[0] = True


        ################### Vertical ####################
        # Check if move made vertical win in move column
        if np.array_equal(move_column[move_row_idx: move_row_idx+4], win_state):
            self.win_conditions[1] = True


        ################### Diagonal ####################
        # Check if move made diagonal win around move slot
           
        # Get diagonal entries from move index in X form
        # Top left to bottom right
        diagonal_1 = np.diagonal(self.gamegrid, offset = move - move_row_idx)

        # Flip columns to get top right to bottom left diagonal entries
        diagonal_2 = np.diagonal(np.fliplr(self.gamegrid), offset = (6 - move) - move_row_idx)

        # Check if either diagonal contains the win state
        len_diag_1 = len(diagonal_1)
        for i in range(len_diag_1 -3):
            if np.array_equal(diagonal_1[i:i+4], win_state):
                self.win_conditions[2] = True

        len_diag_2 = len(diagonal_2)
        for i in range(len_diag_2 -3):
            if np.array_equal(diagonal_2[i:i+4], win_state):
                self.win_conditions[2] = True



    def playGame(self, gameMode = 'Singleplayer', difficulty = 'easy'):

        # In the beginning no winner yet, set win conditions to False

        # Print empty gamegrid
        print(self.gamegrid)

        # Set limit to game running
        while self.num_moves < 42 and not np.any(self.win_conditions):

            # Player 1 move
            player_1_move_succes = False
            while not player_1_move_succes:
                self.currentPlayer = 1
                player_1_move_succes, player_1_move = self.getPlayerMove()

            # Only start checking win conditions after 4 moves have been made by each player
            if self.num_moves >= 7:
                self.checkWinConditions(move = player_1_move)
            if np.any(self.win_conditions):
                continue

            # Singplayer game: play against computer
            if gameMode == 'Singleplayer':
                computer_move_succes = False
                while not computer_move_succes:   
                    self.currentPlayer = 2
                    computer_move_succes, computer_move = self.getComputerMove(difficulty)
                if self.num_moves >= 7:    
                    self.checkWinConditions(move = computer_move)

            # Multiplayer game: play against player 2
            elif gameMode == 'Multiplayer':
                # Player 2 move
                player_2_move_succes = False
                print(self.gamegrid)
                while not player_2_move_succes:
                    self.currentPlayer = 2
                    player_2_move_succes, player_2_move = self.getPlayerMove()
                if self.num_moves >= 7:    
                    self.checkWinConditions(move = player_2_move)
                

            print(self.gamegrid)

        if np.any(self.win_conditions):
            win_idx = np.where(self.win_conditions)[0][0]
            print(f'Game won by player {self.currentPlayer} with {self.win_states[win_idx]} win!')
            print('Winning gamegrid:')
            print(self.gamegrid)

        if self.num_moves == 42:
            print('No more moves possible, game is a draw!')
            print(self.gamegrid)


