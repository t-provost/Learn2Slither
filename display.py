# import os
# os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"
import pygame

CELL_SIZE = 50
BOARD_SIZE = 12

WIDTH = CELL_SIZE * BOARD_SIZE
HEIGHT = CELL_SIZE * BOARD_SIZE


class Display:

    def __init__(self):

        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Learn2Slither")

    def draw(self, board):

        self.screen.fill((0, 0, 0))

        for x in range(BOARD_SIZE):

            for y in range(BOARD_SIZE):

                rec = (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)

                if board.board[y][x] == "0":
                    pygame.draw.rect(self.screen, (50, 50, 50), rec, 1)
                elif board.board[y][x] == "G":
                    pygame.draw.rect(self.screen, (0, 255, 0), rec)
                elif board.board[y][x] == "R":
                    pygame.draw.rect(self.screen, (255, 0, 0), rec)
                elif board.board[y][x] == "H" or board.board[y][x] == "S":
                    pygame.draw.rect(self.screen, (0, 100, 255), rec)

        pygame.display.flip()

    def process_events(self):

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return False

        return True

    def close(self):

        pygame.quit()
