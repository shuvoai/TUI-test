import curses
import psutil
import time


def main(stdscr):
    # Turn off cursor blinking
    curses.curs_set(0)

    # Enable arrow keys
    stdscr.keypad(True)

    history = []

    while True:
        # Clear screen
        stdscr.clear()

        # Get terminal size
        height, width = stdscr.getmaxyx()

        # Draw a simple border box
        for i in range(width):
            stdscr.addch(2, i, "-")
            stdscr.addch(height - 3, i, "-")
        for i in range(2, height - 2):
            stdscr.addch(i, 0, "|")
            stdscr.addch(i, width - 1, "|")

        stdscr.addstr(1, 2, " Minimal TUI CPU Chart Demo ")

        # Read CPU percent
        cpu = psutil.cpu_percent(interval=None)
        history.append(cpu)
        history = history[-(width-4):]  # fit chart width

        # Build chart string
        chart = ""
        blocks = " ▁▂▃▄▅▆▇█"
        for v in history:
            level = int((v / 100) * (len(blocks) - 1))
            chart += blocks[level]

        # Display CPU usage and chart
        stdscr.addstr(4, 2, f"CPU: {cpu:5.1f}%")
        stdscr.addstr(5, 2, chart)

        stdscr.addstr(height - 1, 2, "Press 'q' to quit")

        # Refresh screen
        stdscr.refresh()

        # Non-blocking input check
        stdscr.nodelay(True)
        try:
            key = stdscr.getch()
        except:
            key = -1

        if key == ord('q'):
            break

        # Small delay for smoother updates
        time.sleep(0.2)


curses.wrapper(main)
