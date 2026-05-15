class GameManager:
    def __init__(self):
        self.reset_game()

    def reset_game(self):
        self.remaining = 5
        self.mistakes = 0
        self.game_over = False

    def found_difference(self):
        self.remaining -= 1

    def add_mistake(self):
        self.mistakes += 1

        if self.mistakes >= 3:
            self.game_over = True

    def completed(self):
        return self.remaining == 0