import random as rd


UP = 0
DOWN = 1
LEFT = 2
RIGHT = 3

MOVES = ["UP", "DOWN", "LEFT", "RIGHT"]
ACTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


class Board:

    def __init__(self):
        self.reset()

    def reset(self):

        self.board = [["0" for _ in range(12)] for _ in range(12)]

        for i in range(12):
            self.board[i][0] = "W"
            self.board[i][11] = "W"
        for j in range(12):
            self.board[0][j] = "W"
            self.board[11][j] = "W"

        pos = (rd.randint(1, 10), rd.randint(1, 10))
        while self.board[pos[0]][pos[1]] != "0":
            pos = (rd.randint(1, 10), rd.randint(1, 10))
        self.board[pos[0]][pos[1]] = "H"

        pos2 = (rd.randint(1, 10), rd.randint(1, 10))
        while (
            self.board[pos2[0]][pos2[1]] != "0"
            or (pos2[0] != pos[0] and pos2[1] != pos[1])
            or pos2[0] > pos[0] + 1 or pos2[0] < pos[0] - 1
            or pos2[1] > pos[1] + 1 or pos2[1] < pos[1] - 1
        ):
            pos2 = (rd.randint(1, 10), rd.randint(1, 10))
        self.board[pos2[0]][pos2[1]] = "S"

        pos3 = (rd.randint(1, 10), rd.randint(1, 10))
        while (
            self.board[pos3[0]][pos3[1]] != "0"
            or (pos3[0] != pos2[0] and pos3[1] != pos2[1])
            or pos3[0] > pos2[0] + 1 or pos3[0] < pos2[0] - 1
            or pos3[1] > pos2[1] + 1 or pos3[1] < pos2[1] - 1
        ):
            pos3 = (rd.randint(1, 10), rd.randint(1, 10))
        self.board[pos3[0]][pos3[1]] = "S"

        self.snake = [pos, pos2, pos3]

        self.add_green_apple()
        self.add_green_apple()
        self.add_red_apple()

    def add_green_apple(self):
        pos = (rd.randint(1, 10), rd.randint(1, 10))
        while self.board[pos[0]][pos[1]] != "0":
            pos = (rd.randint(1, 10), rd.randint(1, 10))
        self.board[pos[0]][pos[1]] = "G"

    def add_red_apple(self):
        pos = (rd.randint(1, 10), rd.randint(1, 10))
        while self.board[pos[0]][pos[1]] != "0":
            pos = (rd.randint(1, 10), rd.randint(1, 10))
        self.board[pos[0]][pos[1]] = "R"

    def update_snake_body(self, new_place, move):

        self.board[self.snake[0][0]][self.snake[0][1]] = "H"
        self.board[self.snake[1][0]][self.snake[1][1]] = "S"

        reward = 0
        dir = None

        sh_row = self.snake[0][0]
        sh_col = self.snake[0][1]

        if move == "UP" and sh_row > 0:
            dir = [self.board[i][sh_col] for i in reversed(range(sh_row))]
        elif move == "DOWN" and sh_row < 11:
            dir = [self.board[i][sh_col] for i in range(sh_row + 1, 12)]
        elif move == "LEFT" and sh_col > 0:
            dir = [self.board[sh_row][j] for j in reversed(range(sh_col))]
        elif move == "RIGHT" and sh_col < 11:
            dir = [self.board[sh_row][j] for j in range(sh_col + 1, 12)]

        if dir is not None and len(dir) > 0:
            for cell in dir:
                if cell == "S":
                    reward -= 10
                    break
                elif cell == "G":
                    reward += 5
                elif cell == "R":
                    reward -= 2.5

        if new_place == "0":
            self.board[self.snake[-1][0]][self.snake[-1][1]] = "0"
            self.snake.pop()
            reward = -2.5

        elif new_place == "G":
            self.add_green_apple()
            reward += 25

        elif new_place == "R":
            self.board[self.snake[-1][0]][self.snake[-1][1]] = "0"
            self.snake.pop()
            self.board[self.snake[-1][0]][self.snake[-1][1]] = "0"
            self.snake.pop()
            self.add_red_apple()

            reward -= 25

            if len(self.snake) < 1:
                return True, reward

        return False, reward

    def move_snake(self, action):

        npx = self.snake[0][0] + ACTIONS[action][0]
        npy = self.snake[0][1] + ACTIONS[action][1]

        new_place = self.board[npx][npy]
        if new_place == "W" or new_place == "S":
            return True, -100

        self.snake.insert(0, (npx, npy))
        return self.update_snake_body(new_place, MOVES[action])

    def get_snake_size(self):
        return len(self.snake)

    def get_snake_vision(self):

        sh_row = self.snake[0][0]
        sh_col = self.snake[0][1]

        vision = ""
        for i in range(1, len(self.board) - 1):
            vision += self.board[i][sh_col]
        for j in range(1, len(self.board) - 1):
            vision += self.board[sh_row][j]

        return vision

    def print_snake_vision(self):

        for i in range(12):
            for j in range(12):
                if len(self.snake) > 1 \
                     and (i == self.snake[0][0] or j == self.snake[0][1]):
                    print(self.board[i][j], end=" ")
                else:
                    print(" ", end=" ")
            print()
        print()
