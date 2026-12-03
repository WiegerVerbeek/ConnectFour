from Classes.ConnectFourClass import ConnectFour

if __name__ == "__main__":
    game = ConnectFour()
    play_game = True
    while play_game:
        print('Welcome to ConnectFour! Can you get four tiles in a row?')
        game.playGame(difficulty='easy')
        try:
            new_round = input('Play again? y/n: ')

        except:
            print('Invalid answer, exiting game.')

        if new_round == 'y':
            game.resetGame()
            play_game = True

        elif new_round == 'n':
            print('Exiting game. Thanks for playing!')
            play_game = False

        else:
            print('Invalid answer, exiting game.')
            play_game = False
        