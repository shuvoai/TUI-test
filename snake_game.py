import curses
import random
import time

# Game configuration
SLEEP_TIME = 0.1  # controls speed


def main(stdscr):
    curses.curs_set(0)  # hide cursor
    stdscr.nodelay(True)
    stdscr.keypad(True)

    sh, sw = stdscr.getmaxyx()  # screen height and width
    box = [[3, 3], [sh-3, sw-3]]  # play area margins

    # Draw play area border
    for y in range(box[0][0], box[1][0]+1):
        stdscr.addch(y, box[0][1], '|')
        stdscr.addch(y, box[1][1], '|')
    for x in range(box[0][1], box[1][1]+1):
        stdscr.addch(box[0][0], x, '-')
        stdscr.addch(box[1][0], x, '-')

    # Initial snake: horizontal, moving right, away from walls
    snake = [[sh//2, sw//4 - i] for i in range(3)]
    direction = curses.KEY_RIGHT

    # Initial food
    food = [random.randint(box[0][0]+1, box[1][0]-1),
            random.randint(box[0][1]+1, box[1][1]-1)]
    stdscr.addch(food[0], food[1], '*')

    score = 0

    while True:
        stdscr.addstr(1, 2, f"Score: {score}")

        # Non-blocking input
        key = stdscr.getch()
        if key in [curses.KEY_UP, curses.KEY_DOWN, curses.KEY_LEFT, curses.KEY_RIGHT]:
            # Prevent reversing direction
            if (direction == curses.KEY_UP and key != curses.KEY_DOWN) or \
               (direction == curses.KEY_DOWN and key != curses.KEY_UP) or \
               (direction == curses.KEY_LEFT and key != curses.KEY_RIGHT) or \
               (direction == curses.KEY_RIGHT and key != curses.KEY_LEFT):
                direction = key
        elif key == ord('q'):
            break

        # Calculate new head
        head = snake[0].copy()
        if direction == curses.KEY_UP:
            head[0] -= 1
        elif direction == curses.KEY_DOWN:
            head[0] += 1
        elif direction == curses.KEY_LEFT:
            head[1] -= 1
        elif direction == curses.KEY_RIGHT:
            head[1] += 1

        # Check collisions
        if (head in snake) or \
           head[0] in [box[0][0], box[1][0]] or \
           head[1] in [box[0][1], box[1][1]]:
            msg = " GAME OVER! Press q to quit "
            stdscr.addstr(sh//2, sw//2 - len(msg)//2, msg)
            stdscr.nodelay(False)
            while True:
                if stdscr.getch() == ord('q'):
                    return

        # Insert new head
        snake.insert(0, head)

        # Check if food eaten
        if head == food:
            score += 1
            while True:
                # Ensure new food is not on the snake
                food = [random.randint(box[0][0]+1, box[1][0]-1),
                        random.randint(box[0][1]+1, box[1][1]-1)]
                if food not in snake:
                    break
            stdscr.addch(food[0], food[1], '*')
        else:
            # Remove tail
            tail = snake.pop()
            stdscr.addch(tail[0], tail[1], ' ')

        # Draw snake
        stdscr.addch(snake[0][0], snake[0][1], 'O')
        for segment in snake[1:]:
            stdscr.addch(segment[0], segment[1], 'o')

        stdscr.refresh()
        time.sleep(SLEEP_TIME)


curses.wrapper(main)
