import random as rd
import pickle

from collections import defaultdict


UP = 0
DOWN = 1
LEFT = 2
RIGHT = 3

MOVES = ["UP", "DOWN", "LEFT", "RIGHT"]
ACTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


class QLearningAgent:

    def __init__(self, a=0.01, g=0.95, e=1.0, e_decay=0.995, e_min=0.01):

        self.alpha = a
        self.gamma = g

        self.epsilon = e
        self.epsilon_decay = e_decay
        self.epsilon_min = e_min

        self.q_table = defaultdict(lambda: [0.0, 0.0, 0.0, 0.0])

    def select_possible_moves(self, state):

        if len(state) == 0:
            return [UP, DOWN, LEFT, RIGHT]

        half = len(state) // 2
        h_row = state[:half].find("H")
        h_col = state[half:].find("H")

        if h_row == -1 or h_col == -1:
            return [UP, DOWN, LEFT, RIGHT]

        actions = []

        if h_row > 0 and state[h_row - 1] in ["0", "G", "R"]:
            actions.append(UP)
        if h_row < half - 1 and state[h_row + 1] in ["0", "G", "R"]:
            actions.append(DOWN)
        if h_col > 0 and state[half + h_col - 1] in ["0", "G", "R"]:
            actions.append(LEFT)
        if h_col < half - 1 and state[half + h_col + 1] in ["0", "G", "R"]:
            actions.append(RIGHT)

        if len(actions) == 0:
            return [UP, DOWN, LEFT, RIGHT]
        return actions

    def choose_action(self, state):

        actions = self.select_possible_moves(state)

        if rd.random() < self.epsilon:
            move = rd.randint(0, 3)
            if move not in actions:
                move = rd.choice(actions)
            return move

        values = self.q_table[state]
        best_actions = [a for a in actions if values[a] == max(values)]

        if len(best_actions) == 0:
            best_actions = actions

        return rd.choice(best_actions)

    def update(self, s, a, r, next_state):

        current = self.q_table[s][a]
        future = max(self.q_table[next_state])

        self.q_table[s][a] += self.alpha * (r + self.gamma * future - current)

    def decay_epsilon(self):
        self.epsilon = max(self.epsilon_min, self.epsilon * self.epsilon_decay)

    def save(self, filename):

        with open(filename, "wb") as f:
            pickle.dump(
                {
                    "q_table": dict(self.q_table),
                    "epsilon": self.epsilon
                }, f)
            f.close()

    def load(self, filename):

        try:
            file = open(filename, "rb")
            data = pickle.load(file)
            file.close()
        except FileNotFoundError:
            print(f"File {filename} not found. Starting with a new Q-table.")
            return

        self.q_table = defaultdict(lambda: [0.0, 0.0, 0.0, 0.0])
        self.q_table.update(data["q_table"])
        self.epsilon = data["epsilon"]
