import curses
import time

# Game configuration
PADDLE_HEIGHT = 4
BALL_CHAR = "O"
PADDLE_CHAR = "|"
SLEEP_TIME = 0.05  # controls game speed


def main(stdscr):
    curses.curs_set(0)          # hide cursor
    stdscr.nodelay(True)        # non-blocking input
    stdscr.keypad(True)         # enable arrow keys

    height, width = stdscr.getmaxyx()

    # Initial paddle positions (y-coordinate of top)
    paddle1_y = height // 2 - PADDLE_HEIGHT // 2
    paddle2_y = height // 2 - PADDLE_HEIGHT // 2

    # Paddle x positions
    paddle1_x = 2
    paddle2_x = width - 3

    # Ball position
    ball_x = width // 2
    ball_y = height // 2
    ball_vx = 1
    ball_vy = 1

    # Scores
    score1 = 0
    score2 = 0

    while True:
        stdscr.clear()

        # Update terminal size (in case resized)
        height, width = stdscr.getmaxyx()

        # Draw top/bottom borders
        for x in range(width - 1):
            try:
                stdscr.addch(0, x, "-")
                stdscr.addch(height - 1, x, "-")
            except curses.error:
                pass

        # Clamp paddle positions
        paddle1_y = max(1, min(paddle1_y, height - PADDLE_HEIGHT - 2))
        paddle2_y = max(1, min(paddle2_y, height - PADDLE_HEIGHT - 2))

        # Draw paddles
        for i in range(PADDLE_HEIGHT):
            try:
                stdscr.addch(paddle1_y + i, paddle1_x, PADDLE_CHAR)
                stdscr.addch(paddle2_y + i, paddle2_x, PADDLE_CHAR)
            except curses.error:
                pass

        # Clamp ball position
        ball_y = max(1, min(ball_y, height - 2))
        ball_x = max(1, min(ball_x, width - 2))

        # Draw ball
        try:
            stdscr.addch(ball_y, ball_x, BALL_CHAR)
        except curses.error:
            pass

        # Draw scores
        score_text = f" {score1} : {score2} "
        try:
            stdscr.addstr(
                0, max(0, width // 2 - len(score_text)//2), score_text)
        except curses.error:
            pass

        stdscr.refresh()

        # Handle input
        key = stdscr.getch()
        if key == ord('q'):
            break
        elif key == curses.KEY_UP:
            paddle2_y -= 1
        elif key == curses.KEY_DOWN:
            paddle2_y += 1
        elif key == ord('w'):
            paddle1_y -= 1
        elif key == ord('s'):
            paddle1_y += 1

        # Update ball position
        ball_x += ball_vx
        ball_y += ball_vy

        # Ball collision with top/bottom
        if ball_y <= 1 or ball_y >= height - 2:
            ball_vy *= -1

        # Ball collision with paddles
        if ball_x == paddle1_x + 1 and paddle1_y <= ball_y < paddle1_y + PADDLE_HEIGHT:
            ball_vx *= -1
        elif ball_x == paddle2_x - 1 and paddle2_y <= ball_y < paddle2_y + PADDLE_HEIGHT:
            ball_vx *= -1

        # Ball out of bounds
        if ball_x <= 0:
            score2 += 1
            ball_x, ball_y = width // 2, height // 2
            ball_vx = 1
        elif ball_x >= width - 1:
            score1 += 1
            ball_x, ball_y = width // 2, height // 2
            ball_vx = -1

        time.sleep(SLEEP_TIME)


curses.wrapper(main)
