"""
Dora: Exploring the Digital World
CPE 202L Final Project - Python Text-Based Adventure Game

Story:
    Dora became so addicted to video games that she lost her connection to her
    family and friends. Now she is trapped in the digital world and the player
    must help her find the way home through four levels:
        1. The Binary Forest  - binary puzzle
        2. The FYP River      - boss battle using the backpack (inventory)
        3. The RAM Desert     - real-time button-tapping sprint + random event
        4. The Screen Portal  - riddles and the final choice

Choices along the way raise or lower Dora's "connection" to the real world.
That score (plus a few big decisions) decides which of the endings you get.
"""

import os
import random
import time

try:
    import msvcrt          # Windows only: lets the RAM Desert read keys in real time
except ImportError:
    msvcrt = None          # Mac/Linux: the desert falls back to plain input()

# Text styles (ANSI escape codes)
RESET = "\033[0m"
BOLD = "\033[1m"

# Text colors
RED = "\033[0;31m"
GREEN = "\033[0;32m"
YELLOW = "\033[0;33m"
BLUE = "\033[0;34m"
MAGENTA = "\033[0;35m"
CYAN = "\033[0;36m"
WHITE = "\033[0;37m"
BRIGHT_YELLOW = "\033[0;93m"

DIVIDER = "-" * 82
BANNER_DELAY = 0.3         # scales the pauses inside the win/lose banners (1 = original speed)


# ======================================================================
# ASCII ART BANNERS AND MENU
# ======================================================================

def banner():

    print("\033[0;97m▄\033[0;37m▄\033[0;94m▄▄▄▄▄▄\033[0;34m▄▄▄▄▄▄▄\033[0;37m       ▄\033[0;94m▄▄▄▄\033[0;34m▄▄▄▄▄▄▄\033[0;37m    \033[0;97m▄\033[0;37m▄\033[0;94m▄▄▄▄▄▄▄\033[0;34m▄▄▄▄▄▄\033[0;37m       ▄\033[0;94m▄▄▄▄\033[0;34m▄▄▄▄▄▄▄\033[0;37m   \033[0m")
    print("\033[0;94;47m▄\033[0;37m              \033[0;34m▀▄\033[0;37m   ▄\033[0;97m▀\033[0;37m            \033[0;34m▀▄\033[0;37m  \033[0;94;47m▄\033[0;37m              \033[0;34m▀▄\033[0;37m   ▄\033[0;97m▀\033[0;37m            \033[0;34m▀▄\033[0;37m \033[0m")
    print("\033[0;94m█\033[0;37m               \033[0;34m▐▌\033[0;37m \033[0;94m▐▌\033[0;37m              \033[0;34m▐▌\033[0;37m \033[0;94m█\033[0;37m               \033[0;34m▐▌\033[0;37m \033[0;94m▐▌\033[0;37m              \033[0;34m▐▌\033[0m")
    print("\033[0;94;44m▓\033[0;37m      \033[0;94;44m▒\033[0;94m▀▀\033[0;90;44m░\033[0;37m     \033[0;34m░█\033[0;37m \033[0;94;44m▓\033[0;37m      \033[0;34m█▀\033[0;90m▀\033[0;90;44m▒\033[0;37m     \033[0;34m░█\033[0;37m \033[0;94;44m▓\033[0;37m      \033[0;94;44m▒\033[0;94m▀▀\033[0;90;44m░\033[0;37m     \033[0;34m░█\033[0;37m \033[0;94;44m▓\033[0;37m               \033[0;34m░█\033[0m")
    print("\033[0;94;44m▒\033[0;37m      \033[0;94;44m░\033[0;37m  \033[0;90;44m▒\033[0;37m      \033[0;34m█\033[0;37m \033[0;94;44m▒\033[0;37m      \033[0;34m█\033[0;37m  \033[0;90;44m░\033[0;37m      \033[0;34m█\033[0;37m \033[0;94;44m▒\033[0;37m      \033[0;94;44m░\033[0;37m  \033[0;90;44m▒\033[0;37m     \033[0;34m▐▌\033[0;37m \033[0;94;44m▒\033[0;37m      \033[0;34m█▀▀\033[0;90m▄\033[0;37m      \033[0;34m█\033[0m")
    print("\033[0;94;44m░\033[0;37m      \033[0;34m█\033[0;37m  \033[0;34m█▄\033[0;37m     \033[0;34m█\033[0;37m \033[0;94;44m░\033[0;37m      \033[0;34m█\033[0;37m  \033[0;34m█▄\033[0;37m     \033[0;34m█\033[0;37m \033[0;94;44m░\033[0;37m      \033[0;34m▀▀\033[0;90m▀▀\033[0;37m    \033[0;34m▄▀\033[0;37m  \033[0;94;44m░\033[0;37m      \033[0;34m█\033[0;90m▄▄\033[0;90;44m▒\033[0;37m    \033[0;34m┼┼█\033[0m")
    print("\033[0;34m█┼┼\033[0;37m    \033[0;34m█\033[0;37m   \033[0;90;44m░\033[0;37m    \033[0;34m┼\033[0;90;44m░\033[0;37m \033[0;34m█┼\033[0;37m     \033[0;34m█\033[0;37m   \033[0;90;44m░\033[0;37m    \033[0;34m┼\033[0;90;44m░\033[0;37m \033[0;34m█┼\033[0;37m     \033[0;34m█▀▀▀▄\033[0;37m   \033[0;34m▀▄\033[0;37m  \033[0;34m█┼\033[0;37m            \033[0;34m┼\033[0;94m┼┼\033[0;34m█\033[0m")
    print("\033[0;34m█┼\033[0;94m┼\033[0;34m┼┼\033[0;37m \033[0;34m┼█\033[0;37m   \033[0;90;44m▒\033[0;37m  \033[0;34m┼┼\033[0;94m┼\033[0;90;44m▒\033[0;37m \033[0;34m█┼┼┼┼\033[0;37m \033[0;34m┼█\033[0;37m   \033[0;90;44m▒\033[0;34m┼\033[0;37m  \033[0;34m┼\033[0;94m┼\033[0;90;44m▒\033[0;37m \033[0;34m█┼┼\033[0;37m   \033[0;34m┼\033[0;94;44m░\033[0;37m   \033[0;34m█\033[0;37m    \033[0;34m▐▌\033[0;37m \033[0;34m█┼┼\033[0;37m   \033[0;34m┼█▀▀█┼\033[0;37m   \033[0;34m┼\033[0;94m┼\033[0;34m█\033[0m")
    print("\033[0;34m█┼\033[0;94m┼┼┼\033[0;34m┼\033[0;94m┼\033[0;34m█\033[0;37m   \033[0;90;44m▓\033[0;34m┼┼\033[0;94m┼\033[0;37m┼\033[0;94m┼\033[0;90;44m▓\033[0;37m \033[0;34m█┼\033[0;94m┼┼┼\033[0;34m┼\033[0;94m┼\033[0;34m█\033[0;37m   \033[0;90;44m▓\033[0;94m┼\033[0;34m┼\033[0;37m \033[0;34m┼\033[0;94m┼\033[0;90;44m▓\033[0;37m \033[0;34m█┼\033[0;94m┼\033[0;34m┼┼┼\033[0;94m┼\033[0;90;44m░\033[0;37m   \033[0;90;44m░\033[0;37m   \033[0;34m┼\033[0;94m┼\033[0;90;44m░\033[0;37m \033[0;34m█┼\033[0;94m┼\033[0;34m┼┼┼\033[0;94m┼\033[0;90;44m░\033[0;37m  \033[0;34m█\033[0;94m┼\033[0;34m┼┼\033[0;37m \033[0;34m┼\033[0;94m┼\033[0;90;44m░\033[0m")
    print("\033[0;34m█┼\033[0;94m┼\033[0;97m┼┼\033[0;94m┼\033[0;34m┼█▄\033[0;90m▄▄▀\033[0;97m┼\033[0;94m┼\033[0;37m┼\033[0;97m┼\033[0;90m▐▌\033[0;37m \033[0;34m▐▌\033[0;94m┼\033[0;97m┼┼\033[0;94m┼\033[0;34m┼█▄\033[0;90m▄▄▀\033[0;97m┼\033[0;94m┼\033[0;34m┼\033[0;94m┼\033[0;90m▐▌\033[0;37m \033[0;34m█┼\033[0;94m┼\033[0;97m┼┼\033[0;94m┼\033[0;34m┼\033[0;90;44m▒\033[0;37m   \033[0;90;44m▒\033[0;34m┼\033[0;94m┼\033[0;37m \033[0;94m┼\033[0;34m┼\033[0;90;44m▒\033[0;37m \033[0;34m█┼\033[0;94m┼\033[0;97m┼┼\033[0;94m┼\033[0;34m┼\033[0;90;44m▒\033[0;37m  \033[0;34m█\033[0;94m┼\033[0;97m┼\033[0;94m┼\033[0;34m┼\033[0;94m┼\033[0;34m┼\033[0;90;44m▒\033[0m")
    print("\033[0;34m█┼┼\033[0;94m┼┼┼┼┼\033[0;34m┼\033[0;94m┼\033[0;34m┼┼\033[0;94m┼┼\033[0;37m┼\033[0;90m▄▀\033[0;37m   \033[0;34m▀▄\033[0;94m┼┼\033[0;34m┼┼\033[0;94m┼\033[0;34m┼\033[0;94m┼\033[0;34m┼┼\033[0;94m┼┼┼\033[0;90m▄▀\033[0;37m  \033[0;34m█┼┼\033[0;94m┼┼\033[0;34m┼┼\033[0;90;44m▓\033[0;37m   \033[0;90;44m▓\033[0;94m┼┼┼\033[0;34m┼┼\033[0;90;44m▓\033[0;37m \033[0;34m█┼┼\033[0;94m┼┼\033[0;34m┼┼\033[0;90;44m▓\033[0;37m  \033[0;34m█┼\033[0;94m┼┼┼\033[0;34m┼┼\033[0;90;44m▓\033[0m")
    print("\033[0;34m▀▀▀▀▀▀▀▀▀▀▀▀▀\033[0;90m▀▀\033[0;37m       \033[0;34m▀▀▀▀▀▀▀▀▀▀\033[0;90m▀▀\033[0;37m    \033[0;34m▀▀\033[0;90m▀▀▀▀▀▀\033[0;37m   \033[0;90m▀▀▀▀▀▀▀\033[0;37m \033[0;34m▀▀▀▀▀▀\033[0;90m▀▀\033[0;37m  \033[0;34m▀▀▀▀▀▀\033[0;90m▀▀\033[0m")

    print("┌─╴╷ ╷┌─┐╷  ┌─┐┌─┐╷┌┐╷┌─╴   ╶┬╴╷ ╷┌─╴   ╶┬┐╷┌─╴╷╶┬╴┌─┐╷        ╷ ╷┌─┐┌─┐╷  ╶┬┐")
    print("├╴ ┌┼┘├─┘│  │ │├┬┘││└┤│╶┐    │ ├─┤├╴     ││││╶┐│ │ ├─┤│        │╷││ │├┬┘│   ││")
    print("└─╴╵ ╵╵  └─╴└─┘╵└╴╵╵ ╵└─┘    ╵ ╵ ╵└─╴   ╶┴┘╵└─┘╵ ╵ ╵ ╵└─╴      └┴┘└─┘╵└╴└─╴╶┴┘\n")

def you_lose_banner():
    
        time.sleep(0.1 * BANNER_DELAY)
        print("\033[0;37m                                               \033[0;97m▄\033[0;37m                                              \033[0m")
        time.sleep(0.2 * BANNER_DELAY)
        print("\033[0;37m                                               \033[0;91m██▄\033[0;37m                                            \033[0m")
        time.sleep(0.3 * BANNER_DELAY)
        print("\033[0;37m   \033[0;91m▄\033[0;31m▄\033[0;37m   \033[0;91m▄▄█\033[0;37m                                    \033[0;91m▐█\033[0;91;41m▓\033[0;91m█\033[0;37m                         \033[0;91m▄▄▄▄▄\033[0;37m             \033[0m")
        time.sleep(0.4 * BANNER_DELAY)
        print("\033[0;37m \033[0;97m▄\033[0;91;41m▒▓\033[0;91m█\033[0;37m  \033[0;31m█\033[0;91;41m░▒\033[0;91m█\033[0;37m   \033[0;97m▄\033[0;91m▄\033[0;91;41m█▓\033[0;91m██\033[0;91;41m▓█\033[0;91m▄▄\033[0;37m     \033[0;97m▄\033[0;91m▄\033[0;91;41m█\033[0;37m    \033[0;91;41m█\033[0;91m▄▄\033[0;37m         \033[0;91;41m▓▓▓▒\033[0;37m       \033[0;97m▄\033[0;91m▄\033[0;91;41m█▓\033[0;91m██\033[0;91;41m▓█\033[0;91m▄▄\033[0;37m    \033[0;97m▄\033[0;91m█▀\033[0;91;41m▓\033[0;91m█▀▀▀█\033[0;37m    \033[0;97m▄\033[0;91m▄█\033[0;91;41m▓\033[0;91m██▄\033[0;37m \033[0m")
        time.sleep(0.5 * BANNER_DELAY)
        print("\033[0;31m▄\033[0;91;41m░░▒\033[0;31m█\033[0;37m  \033[0;31m██\033[0;91;41m░▒\033[0;37m  \033[0;91;41m▓\033[0;33m▀\033[0;91;41m▓▓\033[0;33m▀\033[0;37m  \033[0;33m▀\033[0;91;41m▓▓\033[0;91m█\033[0;91;41m▓\033[0;37m   \033[0;91;41m▓\033[0;33m▀\033[0;91;41m▓▓\033[0;37m    \033[0;91;41m▓▓\033[0;91m█\033[0;91;41m▓\033[0;37m        \033[0;91;41m▒▒░\033[0;31m█\033[0;37m      \033[0;91;41m▓\033[0;33m▀\033[0;91;41m▓▓\033[0;33m▀\033[0;37m  \033[0;33m▀\033[0;91;41m▓▓\033[0;91m█\033[0;91;41m▓\033[0;37m   \033[0;33m▀\033[0;91;41m▓▓▒\033[0;33m▄\033[0;37m   \033[0;31m▀\033[0;37m  \033[0;33m▄\033[0;91;41m▓▓▒\033[0;91m▀\033[0;37m  \033[0;91m▀\033[0;91;41m▓▒\033[0m")
        time.sleep(0.6 * BANNER_DELAY)
        print("\033[0;31m▀██\033[0;91;41m░\033[0;31m▌\033[0;37m  \033[0;31m███\033[0;91;41m░\033[0;37m \033[0;91;41m▒▒░░\033[0;37m      \033[0;91;41m░░▒▒\033[0;37m \033[0;91;41m▒▒░░\033[0;37m      \033[0;91;41m░░▒▒\033[0;37m       \033[0;91;41m░\033[0;31m███\033[0;37m     \033[0;91;41m▒▒░░\033[0;37m      \033[0;91;41m░░▒▒\033[0;37m    \033[0;33m▀\033[0;91;41m░\033[0;31m██▄\033[0;37m   \033[0;91;41m▓▒\033[0;33m▀\033[0;91;41m▒\033[0;37m   \033[0;31m▄\033[0;91;41m░\033[0;33m▀\033[0;37m \033[0m")
        time.sleep(0.7 * BANNER_DELAY)
        print("\033[0;37m \033[0;31m▀███\033[0;37m \033[0;31m▄████\033[0;37m \033[0;31m▀\033[0;91;41m░░\033[0;31m█▄\033[0;37m    \033[0;31m▄█\033[0;91;41m░░\033[0;31m▀\033[0;37m \033[0;31m▀\033[0;91;41m░░\033[0;31m█▄\033[0;37m    \033[0;31m▄█\033[0;91;41m░░\033[0;31m▀\033[0;37m       \033[0;31m████\033[0;37m     \033[0;31m▀\033[0;91;41m░░\033[0;31m█▄\033[0;37m    \033[0;31m▄█\033[0;91;41m░░\033[0;31m▀\033[0;37m      \033[0;31m▀██▄\033[0;37m  \033[0;91;41m▒░\033[0;31m██\033[0;37m  \033[0;31m▀\033[0;37m   \033[0;31m▄\033[0m")
        time.sleep(0.8 * BANNER_DELAY)
        print("\033[0;37m   \033[0;31m▀▀█▀████\033[0;37m   \033[0;31m▀███▄▄███▀\033[0;37m     \033[0;31m▀███▄▄███▀\033[0;37m         \033[0;31m▀█▄██▄▄▀\033[0;37m   \033[0;31m▀███▄▄███▀\033[0;37m   \033[0;31m▀▄▄▄▄███▀\033[0;37m   \033[0;31m▀███▄▄▄█▀\033[0;37m \033[0m")
        time.sleep(0.9 * BANNER_DELAY)
        print("\033[0;37m    \033[0;31m▄\033[0;37m  \033[0;31m█▓▓█\033[0;37m     \033[0;31m▀▀▀▀▀▀\033[0;37m         \033[0;31m▀▀▀▀▀▀\033[0;37m             \033[0;31m▀▀▀▀\033[0;37m       \033[0;31m▀▀▀▀▀▀\033[0;37m       \033[0;31m▀▀▀▀▀\033[0;37m        \033[0;31m▀▀▀▀\033[0;37m   \033[0m")
        time.sleep(1 * BANNER_DELAY)
        print("\033[0;37m  \033[0;31m▄██▌\033[0;37m \033[0;31m█▒▒█\033[0;37m                                                                                   \033[0m")
        time.sleep(1.1 * BANNER_DELAY)
        print("\033[0;37m \033[0;31m▐▀▀██▄▓▓▓█\033[0;37m                                                                                   \033[0m")
        time.sleep(1.2 * BANNER_DELAY)
        print("\033[0;37m     \033[0;31m▀▀▀▀▀\033[0;37m                                                                                    \033[0m")
        time.sleep(1.3 * BANNER_DELAY)
        print("")

def you_win_banner():

    time.sleep(0.1 * BANNER_DELAY)
    print("\033[0;97m \033[0;93m▄▄\033[0;97m▄▄▄\033[0;94m   \033[0;97m▄\033[0;37m▄▄\033[0;90m▄▄\033[0;37m \033[0;97m    \033[0;37m▄\033[0;97m▄▄▄\033[0;37m▄▄\033[0;90m▄\033[0;37m    \033[0;97m \033[0;93m▄▄\033[0;97m▄▄▄\033[0;94m   \033[0;97m▄\033[0;37m▄▄\033[0;90m▄▄\033[0;37m      \033[0;97m \033[0;93m▄▄\033[0;97m▄▄▄\033[0;94m  \033[0;97m   \033[0;94m \033[0;97m▄\033[0;37m▄▄\033[0;90m▄▄\033[0;37m \033[0;97m \033[0;93m▄\033[0;97m▄▄\033[0;37m▄\033[0;90m▄\033[0;37m \033[0;97m \033[0;93m▄▄\033[0;34m   \033[0;94m   \033[0;97m▄\033[0;37m▄▄\033[0;90m▄▄\033[0m")
    time.sleep(0.2 * BANNER_DELAY)
    print("\033[0;97m \033[0;93;47m▓▓▓░\033[0;97;44m▒\033[0;94m   \033[0;97;47m▓\033[0;94;44m▓▒░\033[0;34m▓\033[0;37m \033[0;97m  \033[0;93m▄\033[0;93;47m▓░\033[0;97;44m▒░░\033[0;90;44m░▓\033[0;94m█▓\033[0;90m▄\033[0;37m  \033[0;97m \033[0;93;47m▓▓▓░\033[0;97;44m▒\033[0;94m   \033[0;97;47m▓\033[0;94;44m▓▒░\033[0;34m▓\033[0;37m      \033[0;97m \033[0;93;47m▓▓▓░\033[0;97;44m▒\033[0;94m \033[0;97m   \033[0;94m  \033[0;97;47m▓\033[0;94;44m▓▒░\033[0;34m▓\033[0;37m \033[0;97m \033[0;93;47m▓▒\033[0;97;44m▒░\033[0;34m█\033[0;37m \033[0;97m \033[0;93;47m▓▓▓\033[0;94m▄\033[0;34m▄\033[0;94m   \033[0;97;47m▓\033[0;94;44m▓▒░\033[0;34m▓\033[0m")
    time.sleep(0.3 * BANNER_DELAY)
    print("\033[0;97m \033[0;93;47m▒▓░\033[0;97;44m▒░\033[0;94m   \033[0;97;47m▒\033[0;94m█\033[0;94;44m▓▒\033[0;34m█\033[0;37m \033[0;97m \033[0;93m▄\033[0;93;47m▓░\033[0;97;44m▒░\033[0;90;44m░▓\033[0;94m████\033[0;37;44m░\033[0;34m█\033[0;37m \033[0;97m \033[0;93;47m▒▓░\033[0;97;44m▒░\033[0;94m   \033[0;97;47m▒\033[0;94m█\033[0;94;44m▓▒\033[0;34m█\033[0;37m      \033[0;97m \033[0;93;47m▒▓░\033[0;97;44m▒░\033[0;94m  \033[0;97m   \033[0;94m \033[0;97;47m▒\033[0;94m█\033[0;94;44m▓▒\033[0;34m█\033[0;37m \033[0;97m \033[0;93;47m▒\033[0;97;44m▒░\033[0;94m░\033[0;34m█\033[0;37m \033[0;97m \033[0;93;47m▒▓░\033[0;97;44m▒\033[0;94;44m░\033[0;34m▌\033[0;94m  \033[0;97;47m▒\033[0;94m█\033[0;94;44m▓▒\033[0;34m█\033[0m")
    time.sleep(0.4 * BANNER_DELAY)
    print("\033[0;97m \033[0;93;47m█░\033[0;97;44m▒░\033[0;34m█\033[0;94m   \033[0;97;47m░\033[0;94m██\033[0;94;44m▓\033[0;34m█\033[0;37m \033[0;97m \033[0;93;47m█░\033[0;97;44m▒░\033[0;34m█▀▀▀\033[0;97;47m░\033[0;94m███\033[0;34m█\033[0;37m \033[0;97m \033[0;93;47m█░\033[0;97;44m▒░\033[0;34m█\033[0;94m   \033[0;97;47m░\033[0;94m██\033[0;94;44m▓\033[0;34m█\033[0;37m      \033[0;97m \033[0;93;47m█░\033[0;97;44m▒░\033[0;34m█\033[0;94m  \033[0;97m   \033[0;94m \033[0;97;47m░\033[0;94m██\033[0;94;44m▓\033[0;34m█\033[0;37m \033[0;97m \033[0;93;47m░\033[0;97;44m░\033[0;94m░▓\033[0;34m█\033[0;37m \033[0;97m \033[0;93;47m█░\033[0;97;44m▒░\033[0;94m█\033[0;94;44m▓\033[0;94m▄ \033[0;97;47m░\033[0;94m██\033[0;94;44m▓\033[0;34m█\033[0m")
    time.sleep(0.5 * BANNER_DELAY)
    print("\033[0;97m \033[0;94m▐▓\033[0;97;44m░\033[0;90;44m░\033[0;94;44m▄\033[0;94;47m▄▄▄▄\033[0;94m███\033[0;34m█\033[0;37m \033[0;97m \033[0;97;47m▓\033[0;97;44m▒░\033[0;90;44m░\033[0;34m█\033[0;97m   █\033[0;94m███\033[0;34m█\033[0;37m \033[0;97m \033[0;97;47m▓\033[0;97;44m▒░\033[0;90;44m░\033[0;34m▓\033[0;97m   \033[0;94;47m▒\033[0;94m███\033[0;34m█\033[0;37m      \033[0;97m \033[0;97;47m▓\033[0;97;44m▒░\033[0;90;44m░\033[0;34m▓\033[0;97m      \033[0;94;47m░\033[0;94m███\033[0;34m█\033[0;37m \033[0;97m \033[0;97;47m▒\033[0;94m░▓█\033[0;34m█\033[0;37m \033[0;97m \033[0;97;47m▓\033[0;97;44m▒░\033[0;90;44m░\033[0;94;44m▒\033[0;94m█\033[0;94;44m▒░\033[0;94;47m▄\033[0;94m███\033[0;34m█\033[0m")
    time.sleep(0.6 * BANNER_DELAY)
    print("\033[0;97m \033[0;34m ▀\033[0;94m▀▓████\033[0;94;44m█\033[0;94m███\033[0;34m█\033[0;37m \033[0;97m \033[0;97;47m░\033[0;97;44m░\033[0;90;44m░▓\033[0;34m█\033[0;97m   \033[0;94;47m░\033[0;94m███\033[0;34m█\033[0;37m \033[0;97m \033[0;97;47m░\033[0;97;44m░\033[0;90;44m░▓\033[0;34m▓\033[0;97m   \033[0;94;47m▓\033[0;94m███\033[0;34m█\033[0;37m      \033[0;97m \033[0;97;47m░\033[0;97;44m░\033[0;90;44m░▓\033[0;34m▓\033[0;97m     \033[0;34m \033[0;94;47m▓\033[0;94m███\033[0;34m█\033[0;37m \033[0;97m \033[0;97;47m▓\033[0;94m▓██\033[0;34m█\033[0;37m \033[0;97m \033[0;97;47m░\033[0;97;44m░\033[0;90;44m░▓\033[0;94;44m░\033[0;34m█\033[0;94;44m▒\033[0;94m█\033[0;94;44m█\033[0;94m███\033[0;34m█\033[0m")
    time.sleep(0.7 * BANNER_DELAY)
    print("\033[0;97m     \033[0;34m▀▀▀▀\033[0;94;47m▒\033[0;94m██\033[0;94;44m▓\033[0;34m▓\033[0;37m \033[0;97m \033[0;37;44m▓\033[0;90;44m░▓\033[0;94m█\033[0;34m█\033[0;97m   \033[0;94;47m▒\033[0;94m██\033[0;94;44m▓\033[0;34m▓\033[0;37m \033[0;97m \033[0;37;44m▓\033[0;90;44m░▓\033[0;94m█\033[0;34m█\033[0;97m   \033[0;94;47m▒\033[0;94m██\033[0;94;44m▓\033[0;34m▓\033[0;37m      \033[0;97m \033[0;37;44m▓\033[0;90;44m░▓\033[0;94m█\033[0;94;44m░\033[0;97m  ▄  \033[0;34m \033[0;94;47m▒\033[0;94m██\033[0;94;44m▓\033[0;34m▓\033[0;37m \033[0;97m █\033[0;94m███\033[0;34m█\033[0;37m \033[0;97m \033[0;37;44m▓\033[0;90;44m░▓\033[0;94m█\033[0;34m█\033[0;97m \033[0;34m▐\033[0;94;44m▒▓\033[0;94m██\033[0;94;44m▓\033[0;34m▓\033[0m")
    time.sleep(0.8 * BANNER_DELAY)
    print("\033[0;97m ▄▄\033[0;37m▄▄\033[0;90m▄\033[0;97m   \033[0;94;47m▓\033[0;94m█\033[0;94;44m▓▒\033[0;34m▒\033[0;37m \033[0;97m \033[0;37;44m▒\033[0;90;44m▓\033[0;94m██\033[0;34m█\033[0;37m▄\033[0;97m▄▄\033[0;94;47m▓\033[0;94m█\033[0;94;44m▓▒\033[0;34m▒\033[0;37m \033[0;97m \033[0;37;44m▒\033[0;90;44m▓\033[0;94m██\033[0;34m█\033[0;37m▄▄\033[0;90m▄\033[0;94;47m▓\033[0;94m█\033[0;94;44m▓▒\033[0;34m▒\033[0;37m      \033[0;97m \033[0;37;44m▒\033[0;90;44m▓\033[0;94m██\033[0;94;44m▒\033[0;90m▄\033[0;94;47m▄\033[0;94m▓░\033[0;90m▄\033[0;97m \033[0;94;47m▓\033[0;94m█\033[0;94;44m▓▒\033[0;34m▒\033[0;37m \033[0;97m \033[0;97;47m▓\033[0;94m██\033[0;94;44m▓\033[0;34m▓\033[0;37m \033[0;97m \033[0;37;44m▒\033[0;90;44m▓\033[0;94m██\033[0;34m█\033[0;97m  \033[0;34m▐\033[0;94;44m▒\033[0;94m█\033[0;94;44m▓▒\033[0;34m▒\033[0m")
    time.sleep(0.9 * BANNER_DELAY)
    print("\033[0;97m \033[0;37;44m░\033[0;94;44m▓\033[0;94m██\033[0;34m█\033[0;37m▄▄\033[0;90m▄\033[0;94m█\033[0;94;44m▓▒░\033[0;34m░\033[0;37m \033[0;97m \033[0;37;44m░\033[0;94m████████\033[0;94;44m▓▒░\033[0;34m░\033[0;37m \033[0;97m \033[0;37;44m░\033[0;94;44m▓\033[0;94m███████\033[0;94;44m▓▒░\033[0;34m░\033[0;37m      \033[0;97m \033[0;37;44m░\033[0;94;44m▓\033[0;94m██\033[0;94;44m▓\033[0;94m▓████\033[0;94;47m▄\033[0;94m█\033[0;94;44m▓▒░\033[0;34m░\033[0;37m \033[0;97m \033[0;97;47m▒\033[0;94m█\033[0;94;44m▓▒\033[0;34m▒\033[0;37m \033[0;97m \033[0;37;44m░\033[0;94;44m▓\033[0;94m██\033[0;34m█\033[0;97m   \033[0;34m▓\033[0;94;44m▓▒░\033[0;34m░\033[0m")
    time.sleep(1 * BANNER_DELAY)
    print("\033[0;97m \033[0;94;44m░▓\033[0;94m▓█████\033[0;94;44m▒░░\033[0;34m▀\033[0;37m  \033[0;97m \033[0;94m \033[0;90m▀\033[0;94m▓███\033[0;94;44m▓▓▒░░\033[0;34m▀\033[0;37m  \033[0;97m \033[0;94;44m░▓\033[0;94m▓█████\033[0;94;44m▒░░\033[0;94m░\033[0;34m░\033[0;37m      \033[0;97m \033[0;34m▀\033[0;94;44m░▓\033[0;94m▓██\033[0;94;44m▀\033[0;34m▀\033[0;94;44m▀\033[0;94m█\033[0;94;44m▒░░\033[0;94m░\033[0;34m░\033[0;37m  \033[0;97m \033[0;97;47m░\033[0;94;44m▓▒░\033[0;34m░\033[0;37m \033[0;97m \033[0;94;44m░▓\033[0;94m▓█\033[0;34m█\033[0;97m   \033[0;34m ▓\033[0;94;44m░\033[0;94m░\033[0;34m░\033[0m")
    time.sleep(1.1 * BANNER_DELAY)
    print("\033[0;97m \033[0;34m▀▀▀▀▀▀▀▀▀▀\033[0;37m    \033[0;97m \033[0;94m \033[0;97m  \033[0;34m▀▀▀▀▀▀▀\033[0;37m    \033[0;97m \033[0;34m ▀▀▀▀▀▀▀▀▀▀▀\033[0;37m       \033[0;97m   \033[0;34m▀▀▀▀\033[0;94m \033[0;97m  \033[0;34m▀▀\033[0;37m      \033[0;97m \033[0;37m▀\033[0;34m▀▀▀\033[0;37m  \033[0;97m \033[0;34m▀▀▀▀▀\033[0;97m   \033[0;34m  ▀▀\033[0;37m \033[0m")
    time.sleep(1.2 * BANNER_DELAY)
    print("")

def menu():

    print("----------------------------------------------------------------------------------")
    print("\t=== Menu ===")
    print("----------------------------------------------------------------------------------")
    print("\t1. Start Game")
    print("\t2. Instructions")
    print("\t3. Exit")
    print("----------------------------------------------------------------------------------\n")

def game_start_banner():

    print("\033[0;94m▄▄▄▄▄\033[0;37m \033[0;94m▄▄▄▄\033[0;37m \033[0;94m▄▄▄▄▄▄\033[0;37m \033[0;94m▄▄▄▄\033[0;37m      \033[0;34m \033[0;94m▄▄▄\033[0;37m \033[0;94m▄▄▄▄\033[0;37m \033[0;94m▄▄▄▄\033[0;37m \033[0;94m▄▄▄▄\033[0;37m \033[0;94m▄▄▄▄\033[0m")
    print("\033[0;94m██\033[0;34m   \033[0;37m \033[0;94m██\033[0;34m \033[0;94m█\033[0;37m \033[0;94m██\033[0;34m \033[0;94m█\033[0;34m \033[0;94m█\033[0;37m \033[0;94m██\033[0;34m \033[0;94m▀\033[0;37m      \033[0;94m██▀\033[0;34m \033[0;37m \033[0;34m \033[0;94m██\033[0;34m \033[0;37m \033[0;94m██\033[0;34m \033[0;94m█\033[0;37m \033[0;94m██\033[0;34m \033[0;94m█\033[0;37m \033[0;34m \033[0;94m██\033[0;34m \033[0m")
    print("\033[0;94m██\033[0;34m \033[0;94m▄▄\033[0;37m \033[0;94m██▄█\033[0;37m \033[0;94m██\033[0;34m \033[0;94m█\033[0;34m \033[0;94m█\033[0;37m \033[0;94m██▀\033[0;34m \033[0;37m      \033[0;94m▀██▄\033[0;37m \033[0;34m \033[0;94m██\033[0;34m \033[0;37m \033[0;94m██▄█\033[0;37m \033[0;94m██▄▀\033[0;37m \033[0;34m \033[0;94m██\033[0;34m \033[0m")
    print("\033[0;94;44m▐▀\033[0;34m \033[0;94m▀\033[0;94;44m▌\033[0;37m \033[0;94;44m \033[0;94m█\033[0;34m \033[0;94m█\033[0;37m \033[0;94;44m▀\033[0;94m█\033[0;34m \033[0;94m█\033[0;34m \033[0;94;44m▀\033[0;37m \033[0;94;44m \033[0;94m█\033[0;34m \033[0;94m█\033[0;37m      \033[0;34m ▄\033[0;94;44m▀▀\033[0;37m \033[0;34m \033[0;94;44m▐\033[0;94m█\033[0;34m \033[0;37m \033[0;94;44m \033[0;94m█\033[0;34m \033[0;94m█\033[0;37m \033[0;94;44m▀\033[0;94m█\033[0;34m \033[0;94m█\033[0;37m \033[0;34m \033[0;94;44m▐\033[0;94m█\033[0;34m \033[0m")
    print("\033[0;34m▀▀▀▀▀\033[0;37m \033[0;34m▀▀ ▀\033[0;37m \033[0;34m▀▀ ▀ ▀\033[0;37m \033[0;34m▀▀▀▀\033[0;37m      \033[0;34m▀▀▀ \033[0;37m \033[0;34m ▀▀ \033[0;37m \033[0;34m▀▀ ▀\033[0;37m \033[0;34m▀▀ ▀\033[0;37m \033[0;34m ▀▀ \033[0m")
    print("")


# ======================================================================
# GAME DATA
# ======================================================================

# How much each backpack item changes the Monster's strength (Level 2).
ITEM_EFFECTS = {
    "Bottle of Awareness": -50,
    "Glass of Nosiness": +25,
    "Jar of Curiosity": +25,
    "Potion of Focus": -50,
    "Banana of Courage": -25,      # only available if the player took it in Level 1
}

# Random events that can happen in the RAM Desert (Level 3): (description, pixel change)
RANDOM_EVENTS = [
    ("A cool breeze blows through the desert. Dora feels lighter! (-10 pixels)", -10),
    ("A pop-up ad blocks the path! Dora has to run around it. (+10 pixels)", +10),
    ("Nothing happens. The desert is eerily quiet...", 0),
]

# Level 4 riddles: the question, accepted answers, and one clue per mistake.
RIDDLES = [
    {
        "question": "I am a mirror that reflects no face, yet I show you exactly who you are.\nI can travel across oceans in a single second through a screen,\nbut I feel warmest when we are sitting in the same room. What am I?",
        "accepted": ["conversation", "friend", "friendship", "deep friendship", "talk", "chat"],
        "clues": [
            "Clue 1: It involves exchanging thoughts and words.",
            "Clue 2: It is something you have with a close companion.",
            "Clue 3: It begins when one person says 'Hello' and another listens."
        ]
    },
    {
        "question": "Divide me, and I grow stronger. Share me, and I cost you nothing\nbut enrich everyone who holds me. If you keep me locked away\nonly for yourself, I wither and disappear. What am I?",
        "accepted": ["kindness", "affection", "human affection", "love", "compassion"],
        "clues": [
            "Clue 1: A simple smile or helping hand can express it.",
            "Clue 2: It is a warm, caring feeling or action directed toward others.",
            "Clue 3: It is the opposite of cruelty or selfishness."
        ]
    },
    {
        "question": "I am a fabric woven without any cloth, stitched together by late-night talks,\nshared tears, and quiet understanding. I am easily torn by neglect,\nbut when mended carefully, I become stronger than before. What am I?",
        "accepted": ["relationship", "bond", "trust", "bond of trust", "connection"],
        "clues": [
            "Clue 1: It is the invisible link that connects two people together.",
            "Clue 2: It relies heavily on loyalty and keeping promises.",
            "Clue 3: It takes time to build, but a single lie can break it."
        ]
    }
]


# ======================================================================
# PLAYER
# ======================================================================

class Player:
    """Everything the player carries through the story."""

    def __init__(self, name):
        self.name = name
        self.inventory = []        # gifts collected along the way
        self.connection = 0        # grows with kind choices; decides the ending

    def add_item(self, item):
        self.inventory.append(item)

    def has_item(self, item):
        return item in self.inventory


# ======================================================================
# HELPER FUNCTIONS
# ======================================================================

def talk(speaker, color, text, wait=True):
    """Print one line of dialogue; wait for Enter so the player can read it."""
    print(f"{color}{speaker}:{RESET} {text}")
    if wait:
        input()


def dora(text, wait=True):
    talk("Dora", YELLOW, text, wait)


def map_says(text, wait=True):
    talk("Map", CYAN, text, wait)


def scene(text):
    """Print a location title such as 'Entering the Binary Forest...'."""
    print(f"{GREEN}\n\t{text}{RESET}\n")


def get_number(prompt, maximum):
    """Keep asking until the player types a whole number from 1 to maximum."""
    while True:
        answer = input(prompt).strip()
        if answer.isdecimal() and 1 <= int(answer) <= maximum:
            return int(answer)
        print(f"{RED}Invalid input. Enter a number from 1 to {maximum}.{RESET}")


def choose(options, prompt="Your choice: "):
    """Show a numbered list of options and return the number the player picked."""
    for number, text in enumerate(options, start=1):
        print(f"\t{number}. {text}")
    print()
    return get_number(prompt, len(options))


def say_word(word):
    """Dora asks the player to say a magic word; repeat until it is typed correctly."""
    while input(f"{YELLOW}Dora:{RESET} Say '{word.title()}': ").strip().lower() != word:
        print(f"{RED}Dora can't hear you. Type the word exactly.{RESET}")


def ask_name():
    """Ask for the player's name; empty names are not accepted."""
    while True:
        name = input(f"{YELLOW}Dora:{RESET} What is your name? ").strip().title()
        if name:
            return name
        print(f"{RED}Dora needs a name to call you. Please type your name.{RESET}")


def check_exit():
    """Between levels: return True to continue, False if the player quits to the menu."""
    answer = input("Would you like to proceed to the next level? (If yes press enter, otherwise enter q/quit): ")
    if answer.strip().lower() in ("q", "quit"):
        print(f"\n{RED}Leaving the adventure... Returning to the main menu.{RESET}")
        return False
    return True


def is_correct(guess, accepted):
    """A riddle guess is right if it (or any single word in it) is an accepted answer."""
    return guess in accepted or any(word in accepted for word in guess.split())


# ======================================================================
# LEVEL 1 - THE BINARY FOREST (puzzle)
# ======================================================================

def print_binary_table():
    print("=" * 43)
    print(f"{'THE BINARY ALPHABET':^43}")
    print("=" * 43)
    print("| Letter |  Binary   || Letter |  Binary   |")
    print("-" * 43)
    for i in range(ord('A'), ord('Z') + 1, 2):
        char1 = chr(i)
        bin1 = format(i, '08b')
        if i + 1 <= ord('Z'):
            char2 = chr(i + 1)
            bin2 = format(i + 1, '08b')
            print(f"|   {char1}    | {bin1}  ||   {char2}    | {bin2}  |")
        else:
            print(f"|   {char1}    | {bin1}  ||          |           |")
    print("=" * 43)


def level_1(player):
    """Returns True if the player passes the level, False if they lose."""
    dora("We are about to enter the Binary Forest...")
    map_says("The Binary Forest is a place where everything is made up of 0s and 1s.")
    scene("Entering the Binary Forest...")
    time.sleep(1)
    talk("Binary Monkey", BRIGHT_YELLOW,
         f"Hi Dora! Hi {player.name}! \n\tIn order to pass through this forest, you must feed me with my favorite binary fruit.")
    map_says("Everybody knows what is the monkey's favorite fruit...")
    map_says("But a binary monkey can only consume a binary fruit")
    map_says("Use the binary alphabet. But remember that you only have 3 chances to do it right.\n", wait=False)
    input(f"{GREEN}Press enter to see the binary alphabet{RESET}")

    print_binary_table()

    # The answer is the word BANANA written in 8-bit binary, letter by letter.
    correct_answer = " ".join(format(ord(letter), "08b") for letter in "BANANA")

    chances = 3
    while chances > 0:
        fruit = input("\nWhat is the fruit? ")
        if fruit.replace(" ", "") == correct_answer.replace(" ", ""):
            break                                   # correct (spaces don't matter)
        chances -= 1
        print(f"\n{RED}You have {chances} chance(s) left{RESET}")
    else:                                           # ran out of chances
        you_lose_banner()
        return False

    print()
    map_says("Great job! That monkey sure loves binary banana.")

    # DECISION 1: choose a gift (it can help later) or choose kindness instead.
    talk("Binary Monkey", BRIGHT_YELLOW, "Mmm, delicious! Thank you! Please take one gift from my treehouse.", wait=False)
    gift = choose([
        "Running Shoes (light and fast)",
        "Banana of Courage (it glows softly)",
        "Refuse the gift and share a snack with the monkey instead",
    ])
    if gift == 1:
        player.add_item("Running Shoes")
        print(f"\n{GREEN}You received: Running Shoes!{RESET}")
    elif gift == 2:
        player.add_item("Banana of Courage")
        print(f"\n{GREEN}You received: Banana of Courage!{RESET}")
    else:
        player.connection += 1
        print(f"\n{GREEN}The monkey beams. Sharing a meal feels warm.{RESET}")
    input()

    dora("The binary monkey is showing us the way!")
    scene("Exiting the forest...")
    time.sleep(1)
    return True


# ======================================================================
# LEVEL 2 - THE FYP RIVER (inventory + boss battle)
# ======================================================================

def level_2(player):
    """Returns True if the player defeats the monster, False if they lose."""
    print(f"\n{CYAN}Map:{RESET} Your journey has come to the next level.")
    input()
    map_says("You are now on the way to the FYP river.")
    map_says("In order to cross the river, you must help Dora to defeat the Monster of Distraction.\nOtherwise, it will drag Dora to the FYP river.")
    scene("The River...")
    time.sleep(1)

    map_says("The Monster is approaching Dora, open the backpack")
    map_says("Be careful! The monster is made of Distraction. Whatever feeds it makes it stronger.")

    backpack = ["Bottle of Awareness", "Glass of Nosiness", "Jar of Curiosity", "Potion of Focus"]
    if player.has_item("Banana of Courage"):
        backpack.append("Banana of Courage")        # the gift from Level 1 pays off here

    say_word("backpack")
    print(f"\n{MAGENTA}Backpack:{RESET} Hi {player.name}! Choose the item that you think will help defeat the monster")

    monster_strength = 100
    while True:
        print(f"\nMonster Strength: {monster_strength}%")
        print(f"\n{MAGENTA}========== Available Items =========={RESET}")
        for number, item in enumerate(backpack, start=1):
            print(f"{number}. {item}")
        print(f"{MAGENTA}====================================={RESET}")

        item_number = get_number("\nItem NO. to use: ", len(backpack))
        chosen_item = backpack.pop(item_number - 1)
        effect = ITEM_EFFECTS[chosen_item]
        monster_strength += effect
        print(f"\nYou used: {chosen_item}")

        if effect < 0:
            print(f"\n{GREEN}The Monster gets weaker! ({effect:+d}% Monster Strength){RESET}")
        else:
            print(f"\n{RED}Oh no! The monster absorbed the energy! ({effect:+d}% Monster Strength){RESET}")

        if monster_strength <= 0:
            break                                   # monster defeated
        if monster_strength >= 150 or not backpack:
            print(f"\n{RED}The Monster of Distraction drags Dora into the FYP river...{RESET}\n")
            you_lose_banner()
            return False
        print("The fight continues, choose carefully...")

    print(f"{CYAN}\nMap:{RESET} Great job! You helped Dora defeat the monster.")
    input()

    # DECISION 2: comfort Dora or hurry on.
    map_says("But Dora is shaking. The Monster of Distraction really frightened her.", wait=False)
    comfort = choose([
        "Rest for a moment and tell Dora it's okay",
        "Hurry across the bridge before the monster comes back",
    ])
    if comfort == 1:
        player.connection += 1
        dora(f"Thank you, {player.name}. I feel better knowing you're here.")
    else:
        dora("Y-yes... let's hurry.")

    dora("Let's go! Let's cross the bridge.")
    scene("Crossing the Bridge...")
    time.sleep(1)
    return True


# ======================================================================
# LEVEL 3 - THE RAM DESERT (real-time sprint + random event)
# ======================================================================

def run_sprint(target, total, rest_start, rest_duration):
    """
    Dora must collect `target` Enter presses in `total` seconds.
    During the rest window the presses do not count.
    Returns True if she reaches the end, False if time runs out.
    """
    rest_end = rest_start + rest_duration
    presses = 0

    print(f"{GREEN}\nGO!\n{RESET}")
    print("Tap \"Enter\"!\n")

    if msvcrt:
        # Windows: read keys in real time. Throw away anything typed during the countdown.
        while msvcrt.kbhit():
            msvcrt.getch()
        start_time = time.time()

        while True:
            elapsed = time.time() - start_time
            if presses >= target:
                return True
            if elapsed >= total:
                return False

            if rest_start <= elapsed < rest_end:
                left = int(rest_end - elapsed)
                print(f"\r{RED}Dora is catching her breath... Time left: {left}s | Pixels: {presses}/{target}{RESET}   ",
                      end="", flush=True)
                while msvcrt.kbhit():               # presses during the rest are ignored
                    msvcrt.getch()
                time.sleep(0.05)
                continue

            print(f"\rTime left: {int(total - elapsed)}s | Pixels: {presses}/{target}          ", end="", flush=True)
            if msvcrt.kbhit() and msvcrt.getch() in (b'\r', b'\n'):
                presses += 1
            time.sleep(0.01)
    else:
        # Mac/Linux: no real-time keys, so every press is an input() call.
        start_time = time.time()
        while presses < target:
            input()
            elapsed = time.time() - start_time
            if elapsed >= total:
                return False
            if rest_start <= elapsed < rest_end:
                print(f"{RED}Dora is catching her breath... that press didn't count ({int(rest_end - elapsed)}s left){RESET}")
                continue
            presses += 1
            print(f"Time left: {int(total - elapsed)}s | Pixels: {presses}/{target}")
        return True


def level_3(player):
    """Returns True if Dora crosses the desert, False if she is deleted."""
    target_presses = 200
    total_duration = 60
    rest_start = 25
    rest_duration = 10

    print(f"\t\n{GREEN}The RAM Desert...{RESET}")
    time.sleep(1)
    talk("Aladdin", BLUE, f"Hello Dora! Hello {player.name}! You have reached the RAM desert!")
    talk("Aladdin", BLUE, f"Here, everything is deleted every {RED}60{RESET} seconds.")

    # The Level 1 gift pays off here.
    if player.has_item("Running Shoes"):
        dora("Good thing we kept the Running Shoes from the monkey!")
        target_presses -= 40
        print(f"{GREEN}The shoes make Dora faster! (-40 pixels){RESET}\n")

    # RANDOM EVENT: changes how far Dora has to run.
    event_text, change = random.choice(RANDOM_EVENTS)
    print(f"{MAGENTA}[RANDOM EVENT]{RESET} {event_text}")
    target_presses += change
    input()

    # DECISION 3: listen to a message from home (costs time) or ignore it.
    map_says("Wait... a glowing voicemail is drifting toward Dora. It's from her family.", wait=False)
    voicemail = choose([
        "Stop and listen to the message (costs 5 seconds)",
        "Ignore it and keep running",
    ])
    if voicemail == 1:
        total_duration -= 5
        player.connection += 1
        talk("Family", GREEN, "\"Dora, we miss you. Dinner is waiting. Come home soon.\"", wait=False)
        dora("...I miss them too.")
    else:
        print(f"\n{RED}The voicemail fades away into the sand.{RESET}")
        input()

    talk("Aladdin", BLUE, f"To cross the RAM Desert, Dora has to run {target_presses} pixels in {total_duration} seconds.")
    print()
    map_says("You're in control, every time you press the \"ENTER\" key, Dora runs one pixel.")
    map_says(f"The desert is composed of {target_presses} pixels.")
    map_says("Dora will need to catch her breath along the way. Presses while she rests won't count!")
    print()
    talk("Aladdin", BLUE, "Remember that if she fails to reach the end of the desert, she will be deleted forever!")
    print(f"\n{GREEN}Starting in 10 seconds...{RESET}")
    time.sleep(10)

    if run_sprint(target_presses, total_duration, rest_start, rest_duration):
        print(f"\n\n{CYAN}Map:{RESET} Dora reached the end of the desert!")
        return True

    print(f"\n\n{CYAN}Map:{RESET} Dora is deleted forever")
    you_lose_banner()
    return False


# ======================================================================
# LEVEL 4 - THE SCREEN PORTAL (dialogue, riddles, final choice)
# ======================================================================

def level_4(player):
    """Returns True if the player gets Dora through the portal, False otherwise."""
    print(f"\n{CYAN}Map:{RESET} Congratulations! Dora has reached the final and most important level of this journey.")
    input()
    map_says(f"All thanks to you, {player.name}")
    print()
    dora("I can see the Screen Portal!")
    scene("The Screen Portal...")
    time.sleep(1)
    talk("Screen Portal", MAGENTA, "Not so fast!! ")
    talk("Screen Portal", MAGENTA, "In order to pass through, you have to answer 3 of my riddles.")

    # DECISION 4: the tempting shortcut.
    talk("Screen Portal", MAGENTA,
         "...Or there is an easier way. Let Dora stay with me forever and I will open right now.\n"
         "\tNo homework, no chores, and no one waiting for her at home.", wait=False)
    offer = choose([
        "Refuse. Dora is going home, so we will answer your riddles",
        "Accept the shortcut and let Dora stay online forever",
    ])
    if offer == 2:
        talk("Screen Portal", MAGENTA, "Wonderful... welcome home, Dora. Welcome to forever.")
        print(f"{RED}\n\tENDING - LOST IN THE SCREEN{RESET}")
        print(f"{RED}\tDora stayed online forever. Her family never heard from her again.{RESET}\n")
        you_lose_banner()
        return False

    talk("Screen Portal", MAGENTA, "Hmph. Then riddles it is.")
    map_says("Don't worry, he will give you 3 chances to answer and a clue after each of your first two mistakes.")
    time.sleep(1.5)

    for number, riddle in enumerate(RIDDLES, start=1):
        print(f"\nRIDDLE {number}\n")
        print(riddle["question"])

        chances = 3
        solved = False
        while chances > 0 and not solved:
            guess = ""
            while not guess:                        # empty answers are not accepted
                guess = input("\nYour answer: ").strip().lower()
                if not guess:
                    print("Answer cannot be empty! Please type a response.")

            if is_correct(guess, riddle["accepted"]):
                print(f"\n{MAGENTA}Screen Portal:{RESET} Brilliant!\n")
                solved = True
            else:
                chances -= 1
                print(f"\n{MAGENTA}Screen Portal:{RESET} Wrong! You have {chances} chance(s) left.")
                if chances > 0:
                    mistakes = 3 - chances
                    print(f"\n{MAGENTA}Screen Portal:{RESET} {riddle['clues'][mistakes - 1]}")

        if not solved:
            print(f"\n{MAGENTA}Screen Portal:{RESET} Wrong! No one is passing through.")
            you_lose_banner()
            return False

    # DECISION 5: the phone call that decides how connected Dora feels.
    scene("The Screen Portal opens...")
    time.sleep(1)
    map_says("Wait! Dora's phone is ringing. The screen says: \"Mama\".", wait=False)
    call = choose([
        "Tell Dora to answer the call",
        "Tell Dora to ignore it and jump through the portal",
    ])
    if call == 1:
        player.connection += 2
        dora("Mama? ...Yes, it's me. I'm coming home!")
    else:
        dora("(Dora stares at the phone for a second, then jumps through the portal.)")
    return True


# ======================================================================
# ENDINGS
# ======================================================================

def play_outro(title, lines):
    time.sleep(2)
    print(f"{GREEN}\n\n\t{title}{RESET}\n")
    for line in lines:
        time.sleep(2)
        print(f"{GREEN}\t{line}{RESET}")
    time.sleep(3)
    print(f"{GREEN}\n\tThank you for playing our game!{RESET}\n\n")
    time.sleep(2)


def show_ending(player):
    """Pick the ending from how connected the player kept Dora (0 to 5 points)."""
    you_win_banner()

    if player.connection >= 4:
        play_outro("ENDING 1 - RECONNECTED", [
            "Congratulations! You helped Dora to get out of the Digital World.",
            "She answered the call and heard her family's voices again.",
            "Today, gadgets are everywhere.",
            "Everything feels so easy to access",
            "with a click, tap and scroll.",
            "Nothing seems impossible, when you are connected to the internet.",
            "But sometimes, the best way to connect, is to disconnect.",
        ])
    elif player.connection >= 2:
        play_outro("ENDING 2 - HOME, BUT HALF ONLINE", [
            f"You helped Dora to get out of the Digital World, {player.name}.",
            "She is home, but her phone is never far from her hand.",
            "Her family is happy to see her, yet something still feels a little distant.",
            "It is a start. Staying connected takes more than being online.",
        ])
    else:
        play_outro("ENDING 3 - THE DISTANCE AT HOME", [
            "Dora made it out of the Digital World, but she ran so fast she never looked back.",
            "At home, her family felt like strangers, and her screen felt safer.",
            "The way out was never only a portal.",
            "Sometimes the hardest distance to cross is the one across the dinner table.",
        ])


# ======================================================================
# MENU, INSTRUCTIONS AND MAIN LOOP
# ======================================================================

def instructions():
    print(f"\n{BLUE} Instructions =============================================================================================={RESET}")
    time.sleep(.1)
    print("\n\tDora became so addicted to video games to the point that she lost her connection to her family and friends.")
    time.sleep(.2)
    print("\tShe is now trapped in the digital world and needs your help to find her way back home.")
    time.sleep(.3)
    print("\tYour task is to help Dora solve the problems ahead.")
    time.sleep(.4)
    print("\tThe map will show you the way and give you a clue on every challenge.")
    print("\tYour choices along the way decide how the story ends.")
    time.sleep(1)
    print(f"\n{GREEN}Press Enter to return to the main menu.{RESET}")


def intro(player):
    dora(f"Hello, {player.name}! Welcome to the game!")
    dora("But before we start, let's call the Map first...")
    dora("He will help us find the way out of the digital world.")
    say_word("map")

    print(f"\n{CYAN}Map:{RESET} Hello, {player.name}! I'm the Map. Here is the way out of the digital world.\n")
    print("\t 1. The Binary Forest")
    print("\t 2. The FYP River")
    print("\t 3. The RAM Desert")
    print("\t 4. The Screen Portal\n")
    map_says("Each of these places has its own challenge, Dora is counting on you!")


def play_game():
    """One full playthrough. Returns when the player wins, loses or quits."""
    print(DIVIDER)
    game_start_banner()
    time.sleep(.5)

    player = Player(ask_name())
    intro(player)

    for level in (level_1, level_2, level_3):
        if not level(player):
            return
        if not check_exit():
            return

    if level_4(player):
        show_ending(player)


def main():
    os.system("")                  # makes the colors work in older Windows consoles
    banner()
    while True:
        menu()
        choice = get_number("Select: ", 3)

        if choice == 1:
            play_game()
            input(f"\n{GREEN}Press Enter to return to the main menu.{RESET}")
        elif choice == 2:
            instructions()
            input()
        else:
            print(f"\n{RED}Exiting game... Goodbye!{RESET}")
            return


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{RED}Game closed. Goodbye!{RESET}")





        