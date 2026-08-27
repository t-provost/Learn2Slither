import argparse
import time

from board import Board
from agent import QLearningAgent
from display import Display


MOVES = ["UP", "DOWN", "LEFT", "RIGHT"]


def main():

    parser = argparse.ArgumentParser()
    parser.add_argument("-sessions", type=int, default=int(1))
    parser.add_argument("-save")
    parser.add_argument("-load")
    parser.add_argument("-visual", default="off")
    parser.add_argument("-dontlearn", action="store_true")
    parser.add_argument("-step-by-step", action="store_true")
    parser.add_argument("-speed", type=float, default=0.1)
    args = parser.parse_args()

    board = Board()
    agent = QLearningAgent()

    if args.load:
        print(f"Load trained model from {args.load}")
        agent.load(args.load)

    display = None
    quit_requested = False

    if args.visual == "on":
        display = Display()

    max_length = 0
    max_duration = 0

    lengths = []
    durations = []

    for i in range(args.sessions):

        board.reset()
        done = False
        duration = 0

        if display:
            display.draw(board)
            board.print_snake_vision()
            if not display.process_events():
                quit_requested = True
                break

        if args.step_by_step:
            input()
        elif display:
            time.sleep(args.speed)

        while not done:

            state = board.get_snake_vision()
            action = agent.choose_action(state)
            done, reward = board.move_snake(action)

            if display:
                print(f"Action : {MOVES[action]}\n")
                if done is False:
                    board.print_snake_vision()
                    display.draw(board)
                else:
                    print("Game over")
                if not display.process_events():
                    quit_requested = True
                    done = True
                    break

            if not args.dontlearn and len(board.snake) > 0:
                next_state = board.get_snake_vision()
                agent.update(state, action, reward, next_state)

            if args.step_by_step:
                input()
            elif display:
                time.sleep(args.speed)

            length = board.get_snake_size()
            max_length = max(max_length, length)

            duration += 1

        if quit_requested:
            break

        agent.decay_epsilon()

        max_duration = max(max_duration, duration)

        lengths.append(length)
        durations.append(duration)

    print(f"Game over, max length = {max_length}", end="")
    print(f", max duration = {max_duration}")

    if args.save:
        agent.save(args.save)
        print(f"Save learning state in {args.save}")

    if display:
        display.close()


if __name__ == "__main__":
    main()
