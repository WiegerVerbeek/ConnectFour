# In this file the different functions of the ConnectFour class are tested using the python unittest library

import unittest
import numpy as np
from Classes.ConnectFourClass import ConnectFour

game = ConnectFour()

class TestConnectFour(unittest.TestCase):

    # Test if reset game function works
    def test_resetGame(self):
        game.win_conditions = [True, True, True]
        game.currentPlayer = 2
        game.num_moves = 40
        game.gamegrid = np.ones((6,7))

        game.resetGame()
        for i in range(3):
                self.assertFalse(game.win_conditions[i])

        self.assertEqual(game.currentPlayer, 1)
        self.assertEqual(game.num_moves, 0)
        self.assertTrue(np.array_equal(game.gamegrid, np.zeros((6,7), dtype=int)))


    # Test if updating the gamegrid works for all columns 0 to 7, and not anything else
    def test_updateGameGrid_single_move(self):
        game.resetGame()
        for i in range(-10, 10):
            if 0 <= i <= 6:
                self.assertTrue(game.updateGamegrid(i))
            else:
                self.assertFalse(game.updateGamegrid(i))

    
    # Test if placing more than 6 moves in the same column is not possible
    def test_updateGameGrid_same_column(self):
        game.resetGame()
        # Select random column to make move in
        move = np.random.randint(0, 7)

        # The first 6 moves in the same column should be possible, after that not anymore
        for i in range(10):
            if 0 <= i <= 5:
                self.assertTrue(game.updateGamegrid(move))
            else:
                self.assertFalse(game.updateGamegrid(move))


    # Test player input function
    # def test_getPlayerMove(self):
    #         # Get player move
    #         move_succes, move = game.getPlayerMove()
    #         self.assertTrue(move_succes)

    #         # Check if returned move is integer number
    #         move_int = isinstance(move, int)
    #         self.assertTrue(move_int)
    # # This test not so useful since the exceptions are already handled within the function, so it is left out


    # Test random move function
    def test_makeRandomMove(self):
            game.resetGame()
            # Get random move
            move_succes, move = game.makeRandomMove()
            self.assertTrue(move_succes)

            # Check if returned move is integer number
            move_int = isinstance(move, int)
            self.assertTrue(move_int)


    # Test function that makes computer move
    def test_getComputerMove(self):
            game.resetGame()
            # Get computer move
            move_succes, move = game.getComputerMove()
            self.assertTrue(move_succes)
            
            # Check if returned move is integer number
            move_int = isinstance(move, int)
            self.assertTrue(move_int)


    # Test if win condition functions works
    def test_checkWinCondtions(self):
        game.resetGame()
        # Make gamegrid with different win states, test if correct win_condtions are updated

        # No winning state
        move = np.random.randint(0, 7)
        game.updateGamegrid(move)
        game.checkWinConditions(move)

        for i in range(3):
             self.assertFalse(game.win_conditions[i])

        # Horizontal winning state
        game.resetGame()
        # Randomly decide between player 1 and 2
        game.currentPlayer = np.random.randint(1, 3)

        # Add horizontal win state to random row
        row = np.random.randint(1, 6)
        column = np.random.randint(0, 4)
        game.gamegrid[row, column:column+4] = game.currentPlayer*np.ones(4, dtype=int)

        # This is added to make testing possible
        if row != 5:
            game.gamegrid[row+1:, column] = 3

        game.checkWinConditions(column)
        self.assertTrue(game.win_conditions[0])
        self.assertFalse(game.win_conditions[1])
        self.assertFalse(game.win_conditions[2])


        # Vertical winning state
        game.resetGame()
        row = np.random.randint(0, 3)
        column = np.random.randint(0, 7)
        game.gamegrid[row:row+4, column] = game.currentPlayer*np.ones(4, dtype=int)

        # This is added to make testing possible
        if row != 2:
            game.gamegrid[row+4:, column] = 3

        game.checkWinConditions(column)
        self.assertFalse(game.win_conditions[0])
        self.assertTrue(game.win_conditions[1])
        self.assertFalse(game.win_conditions[2])


        # Diagonal winnin state
        game.resetGame()
        row = np.random.randint(0, 3)
        column = np.random.randint(0, 4)

        # Assign diagonal win state
        for i in range(4):
            game.gamegrid[row+i, column+i] = game.currentPlayer

        # This is added to make testing possible
        game.gamegrid[row+1:, column] = 3

        game.checkWinConditions(column)      
        self.assertFalse(game.win_conditions[0])
        self.assertFalse(game.win_conditions[1])
        self.assertTrue(game.win_conditions[2])   
    

if __name__ == '__main__':
        unittest.main()
