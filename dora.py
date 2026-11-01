
RESET = "\033[0m" 
BOLD = "\033[1m" #ibang bold to wag bastos

#mga kulay para masaya ang buuhay
RED = "\033[0;31m"
GREEN = "\033[0;32m"
YELLOW = "\033[0;33m"
BLUE = "\033[0;34m"
MAGENTA = "\033[0;35m"
CYAN = "\033[0;36m"
WHITE = "\033[0;37m"
BRIGHT_YELLOW = "\033[0;93m"

import sys
import time 
import msvcrt
import random

def intro():
    """Print the backstory line by line in green for a dramatic effect."""
    story = [
        "Dora loved her gadget more than anything.",
        "At first, it was just a few minutes of games after school.",
        "Then it became hours... then every single night.",
        "She skipped meals, ignored her family, and stopped answering her friends.",
        "One night, the screen flashed with a blinding light...",
        "When the light faded, Dora was no longer holding the gadget.",
        "She was inside it.",
        "Now she is trapped in the digital world, where everything is made of code.",
        "Her only hope is someone who can guide her through it... YOU.",
        "Help Dora find her way home before she is lost forever.",
    ]

    print()
    for line in story:
        print(f"{GREEN}\t{line}{RESET}")   
        time.sleep(2)                     
    print()

def check_exit():
    """Check if the player wants to exit the game."""
    user_input = input("Would you like to proceed to the next level? (If yes press enter, otherwise enter q/quit): ")
    if user_input.strip().lower() in ['q', 'quit']:
        print(f"\n{RED}Exiting game... Goodbye!{RESET}")
        sys.exit() 

def ask_yes_no(prompt):
    """Keep asking until the player types yes or no. Returns True for yes."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print(f"{RED}Invalid input. Please type y or n.{RESET}")
 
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
        """Display a dramatic banner when the player loses."""
        time.sleep(0.1)
        print("\033[0;37m                                               \033[0;97m▄\033[0;37m                                              \033[0m")
        time.sleep(0.2)
        print("\033[0;37m                                               \033[0;91m██▄\033[0;37m                                            \033[0m")
        time.sleep(0.3)
        print("\033[0;37m   \033[0;91m▄\033[0;31m▄\033[0;37m   \033[0;91m▄▄█\033[0;37m                                    \033[0;91m▐█\033[0;91;41m▓\033[0;91m█\033[0;37m                         \033[0;91m▄▄▄▄▄\033[0;37m             \033[0m")
        time.sleep(0.4)
        print("\033[0;37m \033[0;97m▄\033[0;91;41m▒▓\033[0;91m█\033[0;37m  \033[0;31m█\033[0;91;41m░▒\033[0;91m█\033[0;37m   \033[0;97m▄\033[0;91m▄\033[0;91;41m█▓\033[0;91m██\033[0;91;41m▓█\033[0;91m▄▄\033[0;37m     \033[0;97m▄\033[0;91m▄\033[0;91;41m█\033[0;37m    \033[0;91;41m█\033[0;91m▄▄\033[0;37m         \033[0;91;41m▓▓▓▒\033[0;37m       \033[0;97m▄\033[0;91m▄\033[0;91;41m█▓\033[0;91m██\033[0;91;41m▓█\033[0;91m▄▄\033[0;37m    \033[0;97m▄\033[0;91m█▀\033[0;91;41m▓\033[0;91m█▀▀▀█\033[0;37m    \033[0;97m▄\033[0;91m▄█\033[0;91;41m▓\033[0;91m██▄\033[0;37m \033[0m")
        time.sleep(0.5)
        print("\033[0;31m▄\033[0;91;41m░░▒\033[0;31m█\033[0;37m  \033[0;31m██\033[0;91;41m░▒\033[0;37m  \033[0;91;41m▓\033[0;33m▀\033[0;91;41m▓▓\033[0;33m▀\033[0;37m  \033[0;33m▀\033[0;91;41m▓▓\033[0;91m█\033[0;91;41m▓\033[0;37m   \033[0;91;41m▓\033[0;33m▀\033[0;91;41m▓▓\033[0;37m    \033[0;91;41m▓▓\033[0;91m█\033[0;91;41m▓\033[0;37m        \033[0;91;41m▒▒░\033[0;31m█\033[0;37m      \033[0;91;41m▓\033[0;33m▀\033[0;91;41m▓▓\033[0;33m▀\033[0;37m  \033[0;33m▀\033[0;91;41m▓▓\033[0;91m█\033[0;91;41m▓\033[0;37m   \033[0;33m▀\033[0;91;41m▓▓▒\033[0;33m▄\033[0;37m   \033[0;31m▀\033[0;37m  \033[0;33m▄\033[0;91;41m▓▓▒\033[0;91m▀\033[0;37m  \033[0;91m▀\033[0;91;41m▓▒\033[0m")
        time.sleep(0.6)
        print("\033[0;31m▀██\033[0;91;41m░\033[0;31m▌\033[0;37m  \033[0;31m███\033[0;91;41m░\033[0;37m \033[0;91;41m▒▒░░\033[0;37m      \033[0;91;41m░░▒▒\033[0;37m \033[0;91;41m▒▒░░\033[0;37m      \033[0;91;41m░░▒▒\033[0;37m       \033[0;91;41m░\033[0;31m███\033[0;37m     \033[0;91;41m▒▒░░\033[0;37m      \033[0;91;41m░░▒▒\033[0;37m    \033[0;33m▀\033[0;91;41m░\033[0;31m██▄\033[0;37m   \033[0;91;41m▓▒\033[0;33m▀\033[0;91;41m▒\033[0;37m   \033[0;31m▄\033[0;91;41m░\033[0;33m▀\033[0;37m \033[0m")
        time.sleep(0.7)
        print("\033[0;37m \033[0;31m▀███\033[0;37m \033[0;31m▄████\033[0;37m \033[0;31m▀\033[0;91;41m░░\033[0;31m█▄\033[0;37m    \033[0;31m▄█\033[0;91;41m░░\033[0;31m▀\033[0;37m \033[0;31m▀\033[0;91;41m░░\033[0;31m█▄\033[0;37m    \033[0;31m▄█\033[0;91;41m░░\033[0;31m▀\033[0;37m       \033[0;31m████\033[0;37m     \033[0;31m▀\033[0;91;41m░░\033[0;31m█▄\033[0;37m    \033[0;31m▄█\033[0;91;41m░░\033[0;31m▀\033[0;37m      \033[0;31m▀██▄\033[0;37m  \033[0;91;41m▒░\033[0;31m██\033[0;37m  \033[0;31m▀\033[0;37m   \033[0;31m▄\033[0m")
        time.sleep(0.8)
        print("\033[0;37m   \033[0;31m▀▀█▀████\033[0;37m   \033[0;31m▀███▄▄███▀\033[0;37m     \033[0;31m▀███▄▄███▀\033[0;37m         \033[0;31m▀█▄██▄▄▀\033[0;37m   \033[0;31m▀███▄▄███▀\033[0;37m   \033[0;31m▀▄▄▄▄███▀\033[0;37m   \033[0;31m▀███▄▄▄█▀\033[0;37m \033[0m")
        time.sleep(0.9)
        print("\033[0;37m    \033[0;31m▄\033[0;37m  \033[0;31m█▓▓█\033[0;37m     \033[0;31m▀▀▀▀▀▀\033[0;37m         \033[0;31m▀▀▀▀▀▀\033[0;37m             \033[0;31m▀▀▀▀\033[0;37m       \033[0;31m▀▀▀▀▀▀\033[0;37m       \033[0;31m▀▀▀▀▀\033[0;37m        \033[0;31m▀▀▀▀\033[0;37m   \033[0m")
        time.sleep(1)
        print("\033[0;37m  \033[0;31m▄██▌\033[0;37m \033[0;31m█▒▒█\033[0;37m                                                                                   \033[0m")
        time.sleep(1.1)
        print("\033[0;37m \033[0;31m▐▀▀██▄▓▓▓█\033[0;37m                                                                                   \033[0m")
        time.sleep(1.2)
        print("\033[0;37m     \033[0;31m▀▀▀▀▀\033[0;37m                                                                                    \033[0m")
        time.sleep(1.3)
        print("")

def you_win_banner():
    """Display a celebratory banner when the player wins."""
    time.sleep(0.1)
    print("\033[0;97m \033[0;93m▄▄\033[0;97m▄▄▄\033[0;94m   \033[0;97m▄\033[0;37m▄▄\033[0;90m▄▄\033[0;37m \033[0;97m    \033[0;37m▄\033[0;97m▄▄▄\033[0;37m▄▄\033[0;90m▄\033[0;37m    \033[0;97m \033[0;93m▄▄\033[0;97m▄▄▄\033[0;94m   \033[0;97m▄\033[0;37m▄▄\033[0;90m▄▄\033[0;37m      \033[0;97m \033[0;93m▄▄\033[0;97m▄▄▄\033[0;94m  \033[0;97m   \033[0;94m \033[0;97m▄\033[0;37m▄▄\033[0;90m▄▄\033[0;37m \033[0;97m \033[0;93m▄\033[0;97m▄▄\033[0;37m▄\033[0;90m▄\033[0;37m \033[0;97m \033[0;93m▄▄\033[0;34m   \033[0;94m   \033[0;97m▄\033[0;37m▄▄\033[0;90m▄▄\033[0m")
    time.sleep(0.2)
    print("\033[0;97m \033[0;93;47m▓▓▓░\033[0;97;44m▒\033[0;94m   \033[0;97;47m▓\033[0;94;44m▓▒░\033[0;34m▓\033[0;37m \033[0;97m  \033[0;93m▄\033[0;93;47m▓░\033[0;97;44m▒░░\033[0;90;44m░▓\033[0;94m█▓\033[0;90m▄\033[0;37m  \033[0;97m \033[0;93;47m▓▓▓░\033[0;97;44m▒\033[0;94m   \033[0;97;47m▓\033[0;94;44m▓▒░\033[0;34m▓\033[0;37m      \033[0;97m \033[0;93;47m▓▓▓░\033[0;97;44m▒\033[0;94m \033[0;97m   \033[0;94m  \033[0;97;47m▓\033[0;94;44m▓▒░\033[0;34m▓\033[0;37m \033[0;97m \033[0;93;47m▓▒\033[0;97;44m▒░\033[0;34m█\033[0;37m \033[0;97m \033[0;93;47m▓▓▓\033[0;94m▄\033[0;34m▄\033[0;94m   \033[0;97;47m▓\033[0;94;44m▓▒░\033[0;34m▓\033[0m")
    time.sleep(0.3)
    print("\033[0;97m \033[0;93;47m▒▓░\033[0;97;44m▒░\033[0;94m   \033[0;97;47m▒\033[0;94m█\033[0;94;44m▓▒\033[0;34m█\033[0;37m \033[0;97m \033[0;93m▄\033[0;93;47m▓░\033[0;97;44m▒░\033[0;90;44m░▓\033[0;94m████\033[0;37;44m░\033[0;34m█\033[0;37m \033[0;97m \033[0;93;47m▒▓░\033[0;97;44m▒░\033[0;94m   \033[0;97;47m▒\033[0;94m█\033[0;94;44m▓▒\033[0;34m█\033[0;37m      \033[0;97m \033[0;93;47m▒▓░\033[0;97;44m▒░\033[0;94m  \033[0;97m   \033[0;94m \033[0;97;47m▒\033[0;94m█\033[0;94;44m▓▒\033[0;34m█\033[0;37m \033[0;97m \033[0;93;47m▒\033[0;97;44m▒░\033[0;94m░\033[0;34m█\033[0;37m \033[0;97m \033[0;93;47m▒▓░\033[0;97;44m▒\033[0;94;44m░\033[0;34m▌\033[0;94m  \033[0;97;47m▒\033[0;94m█\033[0;94;44m▓▒\033[0;34m█\033[0m")
    time.sleep(0.4)
    print("\033[0;97m \033[0;93;47m█░\033[0;97;44m▒░\033[0;34m█\033[0;94m   \033[0;97;47m░\033[0;94m██\033[0;94;44m▓\033[0;34m█\033[0;37m \033[0;97m \033[0;93;47m█░\033[0;97;44m▒░\033[0;34m█▀▀▀\033[0;97;47m░\033[0;94m███\033[0;34m█\033[0;37m \033[0;97m \033[0;93;47m█░\033[0;97;44m▒░\033[0;34m█\033[0;94m   \033[0;97;47m░\033[0;94m██\033[0;94;44m▓\033[0;34m█\033[0;37m      \033[0;97m \033[0;93;47m█░\033[0;97;44m▒░\033[0;34m█\033[0;94m  \033[0;97m   \033[0;94m \033[0;97;47m░\033[0;94m██\033[0;94;44m▓\033[0;34m█\033[0;37m \033[0;97m \033[0;93;47m░\033[0;97;44m░\033[0;94m░▓\033[0;34m█\033[0;37m \033[0;97m \033[0;93;47m█░\033[0;97;44m▒░\033[0;94m█\033[0;94;44m▓\033[0;94m▄ \033[0;97;47m░\033[0;94m██\033[0;94;44m▓\033[0;34m█\033[0m")
    time.sleep(0.5)
    print("\033[0;97m \033[0;94m▐▓\033[0;97;44m░\033[0;90;44m░\033[0;94;44m▄\033[0;94;47m▄▄▄▄\033[0;94m███\033[0;34m█\033[0;37m \033[0;97m \033[0;97;47m▓\033[0;97;44m▒░\033[0;90;44m░\033[0;34m█\033[0;97m   █\033[0;94m███\033[0;34m█\033[0;37m \033[0;97m \033[0;97;47m▓\033[0;97;44m▒░\033[0;90;44m░\033[0;34m▓\033[0;97m   \033[0;94;47m▒\033[0;94m███\033[0;34m█\033[0;37m      \033[0;97m \033[0;97;47m▓\033[0;97;44m▒░\033[0;90;44m░\033[0;34m▓\033[0;97m      \033[0;94;47m░\033[0;94m███\033[0;34m█\033[0;37m \033[0;97m \033[0;97;47m▒\033[0;94m░▓█\033[0;34m█\033[0;37m \033[0;97m \033[0;97;47m▓\033[0;97;44m▒░\033[0;90;44m░\033[0;94;44m▒\033[0;94m█\033[0;94;44m▒░\033[0;94;47m▄\033[0;94m███\033[0;34m█\033[0m")
    time.sleep(0.6)
    print("\033[0;97m \033[0;34m ▀\033[0;94m▀▓████\033[0;94;44m█\033[0;94m███\033[0;34m█\033[0;37m \033[0;97m \033[0;97;47m░\033[0;97;44m░\033[0;90;44m░▓\033[0;34m█\033[0;97m   \033[0;94;47m░\033[0;94m███\033[0;34m█\033[0;37m \033[0;97m \033[0;97;47m░\033[0;97;44m░\033[0;90;44m░▓\033[0;34m▓\033[0;97m   \033[0;94;47m▓\033[0;94m███\033[0;34m█\033[0;37m      \033[0;97m \033[0;97;47m░\033[0;97;44m░\033[0;90;44m░▓\033[0;34m▓\033[0;97m     \033[0;34m \033[0;94;47m▓\033[0;94m███\033[0;34m█\033[0;37m \033[0;97m \033[0;97;47m▓\033[0;94m▓██\033[0;34m█\033[0;37m \033[0;97m \033[0;97;47m░\033[0;97;44m░\033[0;90;44m░▓\033[0;94;44m░\033[0;34m█\033[0;94;44m▒\033[0;94m█\033[0;94;44m█\033[0;94m███\033[0;34m█\033[0m")
    time.sleep(0.7)
    print("\033[0;97m     \033[0;34m▀▀▀▀\033[0;94;47m▒\033[0;94m██\033[0;94;44m▓\033[0;34m▓\033[0;37m \033[0;97m \033[0;37;44m▓\033[0;90;44m░▓\033[0;94m█\033[0;34m█\033[0;97m   \033[0;94;47m▒\033[0;94m██\033[0;94;44m▓\033[0;34m▓\033[0;37m \033[0;97m \033[0;37;44m▓\033[0;90;44m░▓\033[0;94m█\033[0;34m█\033[0;97m   \033[0;94;47m▒\033[0;94m██\033[0;94;44m▓\033[0;34m▓\033[0;37m      \033[0;97m \033[0;37;44m▓\033[0;90;44m░▓\033[0;94m█\033[0;94;44m░\033[0;97m  ▄  \033[0;34m \033[0;94;47m▒\033[0;94m██\033[0;94;44m▓\033[0;34m▓\033[0;37m \033[0;97m █\033[0;94m███\033[0;34m█\033[0;37m \033[0;97m \033[0;37;44m▓\033[0;90;44m░▓\033[0;94m█\033[0;34m█\033[0;97m \033[0;34m▐\033[0;94;44m▒▓\033[0;94m██\033[0;94;44m▓\033[0;34m▓\033[0m")
    time.sleep(0.8)
    print("\033[0;97m ▄▄\033[0;37m▄▄\033[0;90m▄\033[0;97m   \033[0;94;47m▓\033[0;94m█\033[0;94;44m▓▒\033[0;34m▒\033[0;37m \033[0;97m \033[0;37;44m▒\033[0;90;44m▓\033[0;94m██\033[0;34m█\033[0;37m▄\033[0;97m▄▄\033[0;94;47m▓\033[0;94m█\033[0;94;44m▓▒\033[0;34m▒\033[0;37m \033[0;97m \033[0;37;44m▒\033[0;90;44m▓\033[0;94m██\033[0;34m█\033[0;37m▄▄\033[0;90m▄\033[0;94;47m▓\033[0;94m█\033[0;94;44m▓▒\033[0;34m▒\033[0;37m      \033[0;97m \033[0;37;44m▒\033[0;90;44m▓\033[0;94m██\033[0;94;44m▒\033[0;90m▄\033[0;94;47m▄\033[0;94m▓░\033[0;90m▄\033[0;97m \033[0;94;47m▓\033[0;94m█\033[0;94;44m▓▒\033[0;34m▒\033[0;37m \033[0;97m \033[0;97;47m▓\033[0;94m██\033[0;94;44m▓\033[0;34m▓\033[0;37m \033[0;97m \033[0;37;44m▒\033[0;90;44m▓\033[0;94m██\033[0;34m█\033[0;97m  \033[0;34m▐\033[0;94;44m▒\033[0;94m█\033[0;94;44m▓▒\033[0;34m▒\033[0m")
    time.sleep(0.9)
    print("\033[0;97m \033[0;37;44m░\033[0;94;44m▓\033[0;94m██\033[0;34m█\033[0;37m▄▄\033[0;90m▄\033[0;94m█\033[0;94;44m▓▒░\033[0;34m░\033[0;37m \033[0;97m \033[0;37;44m░\033[0;94m████████\033[0;94;44m▓▒░\033[0;34m░\033[0;37m \033[0;97m \033[0;37;44m░\033[0;94;44m▓\033[0;94m███████\033[0;94;44m▓▒░\033[0;34m░\033[0;37m      \033[0;97m \033[0;37;44m░\033[0;94;44m▓\033[0;94m██\033[0;94;44m▓\033[0;94m▓████\033[0;94;47m▄\033[0;94m█\033[0;94;44m▓▒░\033[0;34m░\033[0;37m \033[0;97m \033[0;97;47m▒\033[0;94m█\033[0;94;44m▓▒\033[0;34m▒\033[0;37m \033[0;97m \033[0;37;44m░\033[0;94;44m▓\033[0;94m██\033[0;34m█\033[0;97m   \033[0;34m▓\033[0;94;44m▓▒░\033[0;34m░\033[0m")
    time.sleep(1)
    print("\033[0;97m \033[0;94;44m░▓\033[0;94m▓█████\033[0;94;44m▒░░\033[0;34m▀\033[0;37m  \033[0;97m \033[0;94m \033[0;90m▀\033[0;94m▓███\033[0;94;44m▓▓▒░░\033[0;34m▀\033[0;37m  \033[0;97m \033[0;94;44m░▓\033[0;94m▓█████\033[0;94;44m▒░░\033[0;94m░\033[0;34m░\033[0;37m      \033[0;97m \033[0;34m▀\033[0;94;44m░▓\033[0;94m▓██\033[0;94;44m▀\033[0;34m▀\033[0;94;44m▀\033[0;94m█\033[0;94;44m▒░░\033[0;94m░\033[0;34m░\033[0;37m  \033[0;97m \033[0;97;47m░\033[0;94;44m▓▒░\033[0;34m░\033[0;37m \033[0;97m \033[0;94;44m░▓\033[0;94m▓█\033[0;34m█\033[0;97m   \033[0;34m ▓\033[0;94;44m░\033[0;94m░\033[0;34m░\033[0m")
    time.sleep(1.1)
    print("\033[0;97m \033[0;34m▀▀▀▀▀▀▀▀▀▀\033[0;37m    \033[0;97m \033[0;94m \033[0;97m  \033[0;34m▀▀▀▀▀▀▀\033[0;37m    \033[0;97m \033[0;34m ▀▀▀▀▀▀▀▀▀▀▀\033[0;37m       \033[0;97m   \033[0;34m▀▀▀▀\033[0;94m \033[0;97m  \033[0;34m▀▀\033[0;37m      \033[0;97m \033[0;37m▀\033[0;34m▀▀▀\033[0;37m  \033[0;97m \033[0;34m▀▀▀▀▀\033[0;97m   \033[0;34m  ▀▀\033[0;37m \033[0m")
    time.sleep(1.2)
    print("")

def flush_input():
    """Throw away any keys waiting in the keyboard buffer."""
    while msvcrt.kbhit():          
        msvcrt.getch()           

def show_profile(player):
    """Display the player's current stats."""
    backpack = ", ".join(player["backpack"]) or "Empty"
    print(f"\n{MAGENTA}========== PLAYER PROFILE =========={RESET}")
    print(f"  Name       : {player['name']}")
    print(f"  Battery    : {player['battery']}%")
    print(f"  Connection : {player['connection']}")
    print(f"  Backpack   : {backpack}")
    print(f"{MAGENTA}===================================={RESET}\n")

def menu():
    """Display the main menu, validate the player's choice, and return it."""
    print("-" * 82)
    print("\t=== Menu ===")
    print("-" * 82)
    print("\t1. Start Game")
    print("\t2. Instructions")
    print("\t3. Exit")
    print("-" * 82 + "\n")

    while True:
        select = input("Select: ").strip()
        if select in ("1", "2", "3"):
            return select                                  
        print(f"{RED}Invalid Input. Try again.{RESET}")

def game_start_banner():
    """Display a banner when the game starts."""
    print("\033[0;94m▄▄▄▄▄\033[0;37m \033[0;94m▄▄▄▄\033[0;37m \033[0;94m▄▄▄▄▄▄\033[0;37m \033[0;94m▄▄▄▄\033[0;37m      \033[0;34m \033[0;94m▄▄▄\033[0;37m \033[0;94m▄▄▄▄\033[0;37m \033[0;94m▄▄▄▄\033[0;37m \033[0;94m▄▄▄▄\033[0;37m \033[0;94m▄▄▄▄\033[0m")
    print("\033[0;94m██\033[0;34m   \033[0;37m \033[0;94m██\033[0;34m \033[0;94m█\033[0;37m \033[0;94m██\033[0;34m \033[0;94m█\033[0;34m \033[0;94m█\033[0;37m \033[0;94m██\033[0;34m \033[0;94m▀\033[0;37m      \033[0;94m██▀\033[0;34m \033[0;37m \033[0;34m \033[0;94m██\033[0;34m \033[0;37m \033[0;94m██\033[0;34m \033[0;94m█\033[0;37m \033[0;94m██\033[0;34m \033[0;94m█\033[0;37m \033[0;34m \033[0;94m██\033[0;34m \033[0m")
    print("\033[0;94m██\033[0;34m \033[0;94m▄▄\033[0;37m \033[0;94m██▄█\033[0;37m \033[0;94m██\033[0;34m \033[0;94m█\033[0;34m \033[0;94m█\033[0;37m \033[0;94m██▀\033[0;34m \033[0;37m      \033[0;94m▀██▄\033[0;37m \033[0;34m \033[0;94m██\033[0;34m \033[0;37m \033[0;94m██▄█\033[0;37m \033[0;94m██▄▀\033[0;37m \033[0;34m \033[0;94m██\033[0;34m \033[0m")
    print("\033[0;94;44m▐▀\033[0;34m \033[0;94m▀\033[0;94;44m▌\033[0;37m \033[0;94;44m \033[0;94m█\033[0;34m \033[0;94m█\033[0;37m \033[0;94;44m▀\033[0;94m█\033[0;34m \033[0;94m█\033[0;34m \033[0;94;44m▀\033[0;37m \033[0;94;44m \033[0;94m█\033[0;34m \033[0;94m█\033[0;37m      \033[0;34m ▄\033[0;94;44m▀▀\033[0;37m \033[0;34m \033[0;94;44m▐\033[0;94m█\033[0;34m \033[0;37m \033[0;94;44m \033[0;94m█\033[0;34m \033[0;94m█\033[0;37m \033[0;94;44m▀\033[0;94m█\033[0;34m \033[0;94m█\033[0;37m \033[0;34m \033[0;94;44m▐\033[0;94m█\033[0;34m \033[0m")
    print("\033[0;34m▀▀▀▀▀\033[0;37m \033[0;34m▀▀ ▀\033[0;37m \033[0;34m▀▀ ▀ ▀\033[0;37m \033[0;34m▀▀▀▀\033[0;37m      \033[0;34m▀▀▀ \033[0;37m \033[0;34m ▀▀ \033[0;37m \033[0;34m▀▀ ▀\033[0;37m \033[0;34m▀▀ ▀\033[0;37m \033[0;34m ▀▀ \033[0m")
    print("")

def game_start():
    """Intro choice, banner, name input, and profile. Returns the player dictionary."""
    print("-" * 82)

    if ask_yes_no(f"{YELLOW}Would you like to see the backstory? (y/n): {RESET}"):
        intro()

    game_start_banner()
    time.sleep(.5)

    while True:
        name = input(f"{YELLOW}Dora:{RESET} What is your name? ").strip().capitalize()
        if name:                                  
            break
        print(f"{RED}Name cannot be blank. Please type your name.{RESET}")

    player = {
        "name": name,
        "battery": 100,
        "connection": 0,
        "backpack": [],
    }

    show_profile(player)
    input(f"{GREEN}Press Enter to continue...{RESET}")
    return player


SEARCH_COST = 2                     

CRUCIAL_ITEMS = {                    
    "Focus Lens": "Level 2 - The FYP River",
    "Turbo Sneakers": "Level 3 - The RAM Desert",
    "Wisdom Chip": "Level 4 - The Screen Portal",
}

JUNK_ITEMS = ["Dead Pixel", "Rusty Coin", "Tangled Cable", "Cracked Screen Shard"]

EMPTY_MESSAGES = [
    "You dig through the leaves, but find only drifting 0s and 1s.",
    "You find a rock. It is just a rock.",
    "A glitchy bush rustles, but nothing is inside.",
]


def search_forest(player):
    """Optional: the player may search the forest as many times as they like."""
    print(f"{CYAN}Map:{RESET} Some items in this forest are CRUCIAL for the levels ahead. Each search costs {SEARCH_COST}% battery.")

    if not ask_yes_no(f"\n{YELLOW}Would you like to search the forest? (y/n): {RESET}"):
        print(f"\n{WHITE}You skip the search and head deeper into the forest.{RESET}")
        return                                            

    while True:
        if player["battery"] <= SEARCH_COST:               
            print(f"\n{RED}Your battery is too low to keep searching!{RESET}")
            break

        player["battery"] -= SEARCH_COST
        print(f"\n{WHITE}Searching... Battery: {player['battery']}%{RESET}")
        time.sleep(1)
        roll = random.randint(1, 100)                      

        if roll <= 15:                                     
            missing = []
            for item in CRUCIAL_ITEMS:                     
                if item not in player["backpack"]:
                    missing.append(item)
            if missing:
                found = random.choice(missing)
                player["backpack"].append(found)
                print(f"{BRIGHT_YELLOW}CRUCIAL ITEM FOUND: {found}!{RESET}")
                print(f"{BRIGHT_YELLOW}Keep it safe. You will need it in {CRUCIAL_ITEMS[found]}.{RESET}")
            else:
                print(f"{WHITE}You already have every crucial item. This spot is empty.{RESET}")
        elif roll <= 30:                                   
            player["battery"] = min(100, player["battery"] + 15)
            print(f"{GREEN}You found a Battery Pack! +15 Battery. Battery: {player['battery']}%{RESET}")
        elif roll <= 45:                                    
            player["backpack"].append("Shield Leaf")
            print(f"{GREEN}You found a Shield Leaf! It will block the damage from one wrong answer.{RESET}")
        elif roll <= 65:                                    
            junk = random.choice(JUNK_ITEMS)
            player["backpack"].append(junk)
            print(f"{WHITE}You picked up: {junk}. It doesn't seem useful.{RESET}")
        else:                                              
            print(f"{WHITE}{random.choice(EMPTY_MESSAGES)}{RESET}")

        if not ask_yes_no(f"\n{YELLOW}Search again? (y/n): {RESET}"):
            break

    owned = []
    for item in CRUCIAL_ITEMS:
        if item in player["backpack"]:
            owned.append(item)

    print(f"\n{MAGENTA}--- Search finished ---{RESET}")
    print(f"Crucial items found: {len(owned)} of {len(CRUCIAL_ITEMS)}")
    for item in owned:
        print(f"  * {item} (needed in {CRUCIAL_ITEMS[item]})")

def ask_choice(prompt, valid):
    """Keep asking until the player types one of the valid options. Returns it."""
    while True:
        answer = input(prompt).strip()
        if answer in valid:
            return answer
        print(f"{RED}Invalid input. Choose from: {', '.join(valid)}.{RESET}")

def level_1(player):
    """Level 1: The Binary Forest. Search the forest, then decode the monkey's favorite fruit."""
    name = player["name"]                                  

    print(f"{YELLOW}Dora:{RESET} We are about to enter the Binary Forest...")
    input()
    print(f"{CYAN}Map:{RESET} The Binary Forest is a place where everything is made up of 0s and 1s.")
    input()
    print(f"{GREEN}\n\tEntering the Binary Forest...{RESET}\n")
    time.sleep(1)

    search_forest(player)                                   

    print(f"\n{GREEN}\tA rustle in the trees... the Binary Monkey appears!{RESET}\n")
    time.sleep(1)
    print(f"{BRIGHT_YELLOW}Binary Monkey:{RESET} Hi Dora! Hi {name}! \n\tIn order to pass through this forest, you must feed me with my favorite binary fruit.")
    input()
    print(f"{CYAN}Map:{RESET} Everybody knows what is the monkey's favorite fruit...")
    input()
    print(f"{CYAN}Map:{RESET} But a binary monkey can only consume a binary fruit")
    input()
    print(f"{CYAN}Map:{RESET} Use the binary alphabet. But be careful: every wrong answer drains 10% of Dora's battery.\n")
    print(f"{GREEN}Press enter to see the binary alphabet{RESET}")
    input()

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

    correct_answer = "01000010 01000001 01001110 01000001 01001110 01000001"

    print(f"\n{BRIGHT_YELLOW}Binary Monkey:{RESET} Hehe... this is hard, isn't it? I could just tell you the answer.")
    input()
    print(f"{BRIGHT_YELLOW}Binary Monkey:{RESET} It will only cost you 20% of your battery.\n")
    print("\t1. Decode it myself")
    print("\t2. Take the shortcut (-20% battery)")
    choice = ask_choice("\nYour choice: ", ("1", "2"))

    if choice == "2":                                      
        player["battery"] -= 20
        player["connection"] -= 1                           
        print(f"\n{BRIGHT_YELLOW}Binary Monkey:{RESET} Psst... it's {correct_answer}. Don't tell anyone!")
        print(f"{RED}-20 Battery. Battery: {player['battery']}%{RESET}")
        input()
        print(f"{CYAN}Map:{RESET} That was quick... but was it worth it?")
        input()

        if player["battery"] <= 0:                        
            you_lose_banner()
            sys.exit()
    else:                                                
        player["connection"] += 1                         

        while True:
            fruit = input("\nWhat is the fruit? ").strip()

            if fruit.replace(" ", "") == correct_answer.replace(" ", ""):
                break                                      

            if "Shield Leaf" in player["backpack"]:
                player["backpack"].remove("Shield Leaf")   
                print(f"\n{GREEN}Wrong, but your Shield Leaf absorbed the damage! Battery: {player['battery']}%{RESET}")
            else:
                player["battery"] -= 10
                print(f"\n{RED}Wrong! -10 Battery. Battery: {player['battery']}%{RESET}")

            if player["battery"] <= 0:                    
                you_lose_banner()
                sys.exit()

        print(f"{CYAN}\nMap:{RESET} Great job! That monkey sure loves binary banana.")
        input()

    player["backpack"].append("Binary Key")               

    print(f"{BRIGHT_YELLOW}Binary Monkey:{RESET} Take this Binary Key. You may need it later.")
    input()
    print(f"{YELLOW}Dora:{RESET} The binary monkey is showing us the way!")
    input()
    print(f"{GREEN}\n\tExiting the forest...{RESET}\n")
    time.sleep(1)

    check_exit()   

def check_battery(player):
    """End the game if Dora's battery has run out."""
    if player["battery"] <= 0:
        you_lose_banner()
        sys.exit()

def level_2(player):
    """Level 2: The FYP River. Resist distractions, then defeat the Monster of Distraction."""
    name = player["name"]

    print(f"\n{CYAN}Map:{RESET} Your journey has come to the next level.")
    input()
    print(f"{CYAN}Map:{RESET} You are now on the way to the FYP river.")
    input()
    print(f"{CYAN}Map:{RESET} In order to cross the river, you must help Dora to defeat the Monster of Distraction.\nOtherwise, it will drag Dora to the FYP river.")
    input()
    print(f"{GREEN}\tThe River...{RESET}\n")
    time.sleep(1)

    print(f"{CYAN}Map:{RESET} Careful... a glowing notification is floating toward Dora.\n")
    print("\t1. Ignore it and keep walking")
    print("\t2. Peek at it, just for a second")
    print("\t3. Open it and scroll")
    choice = ask_choice("\nYour choice: ", ("1", "2", "3"))

    if choice == "1":
        player["connection"] += 1
        print(f"\n{GREEN}You resist. Dora feels a little more like herself.{RESET}")
    elif choice == "2":
        player["battery"] -= 5
        print(f"\n{YELLOW}Just a second... turned into a minute. (-5 Battery){RESET}")
    else:
        player["connection"] -= 1
        player["battery"] -= 10
        print(f"\n{RED}You scroll... and scroll... (-10 Battery){RESET}")
    check_battery(player)
    input()

    print(f"{BRIGHT_YELLOW}Stranded Avatar:{RESET} Help... my game froze and I can't log out!\n")
    print("\t1. Stop and help the avatar (-10% battery)")
    print("\t2. Walk past, the river is waiting")
    choice = ask_choice("\nYour choice: ", ("1", "2"))

    if choice == "1":
        player["connection"] += 2
        player["battery"] -= 10
        print(f"\n{GREEN}You reboot the avatar's game. (-10 Battery){RESET}")
        print(f"{BRIGHT_YELLOW}Stranded Avatar:{RESET} Thank you! A real friend is worth more than any high score.")
    else:
        print(f"\n{WHITE}You tell yourself you are too busy. The avatar's voice fades behind you...{RESET}")
    check_battery(player)
    input()

    # --- The fight ---
    print(f"{CYAN}Map:{RESET} The Monster is approaching Dora, open the backpack")
    input()

    fight_items = ["Bottle of Awareness", "Glass of Nosiness", "Jar of Curiosity", "Potion of Focus"]
    helpful_items = ("Bottle of Awareness", "Potion of Focus")
    has_lens = "Focus Lens" in player["backpack"]          

    open_backpack = input(f"{YELLOW}Dora:{RESET} Say 'Backpack': ").strip().lower()
    if open_backpack != "backpack":
        while True:
            open_backpack = input(f"{YELLOW}Dora:{RESET} Say 'Backpack': ").strip().lower()
            if open_backpack == "backpack":
                break

    print(f"\n{MAGENTA}Backpack:{RESET} Hi {name}! Choose the item that you think will help the monster")
    if has_lens:
        print(f"{CYAN}Map:{RESET} Your Focus Lens glows... you can see what each item really does!")

    monster_strength = 100

    while True:
        print(f"\nMonster Strength: {monster_strength}%   |   Battery: {player['battery']}%")
        print(f"\n{MAGENTA}========== Available Items =========={RESET}")
        for i, item in enumerate(fight_items, start=1):
            if has_lens and item in helpful_items:
                print(f"{i}. {item}  {GREEN}[weakens the monster]{RESET}")
            elif has_lens:
                print(f"{i}. {item}  {RED}[feeds the monster]{RESET}")
            else:
                print(f"{i}. {item}")
        print(f"{MAGENTA}====================================={RESET}")

        item_num = input("\nItem NO. to use: ").strip()

        if not item_num.isdigit() or not (1 <= int(item_num) <= len(fight_items)):
            print("\nInvalid choice! Choose a valid item number.")
            continue

        chosen_item = fight_items.pop(int(item_num) - 1)
        print(f"\nYou used: {chosen_item}")

        match chosen_item:
            case "Bottle of Awareness" | "Potion of Focus":
                monster_strength -= 50
                print(f"\n{GREEN}The Monster gets weaker! (-50% Monster Strength){RESET}")

            case "Glass of Nosiness" | "Jar of Curiosity":
                monster_strength += 25
                player["battery"] -= 10
                print(f"\n{RED}Oh no! The monster absorbed the energy! (+25% Monster Strength, -10 Battery){RESET}")

        check_battery(player)

        if monster_strength <= 0:
            break
        elif monster_strength >= 150:
            you_lose_banner()
            sys.exit()
        elif len(fight_items) == 0:
            you_lose_banner()
            sys.exit()
        else:
            print("The fight continues, choose carefully...")

    print(f"{CYAN}\nMap:{RESET} Great job! You helped Dora defeat the monster.")
    input()
    print(f"{YELLOW}Dora:{RESET} Let's go! Let's cross the bridge.")
    input()
    print(f"{GREEN}\n\tCrossing the Bridge...{RESET}\n")
    time.sleep(1)

    check_exit()
   
def level_3(player):
    """Level 3: The RAM Desert. Tap Enter fast enough to cross before time runs out."""
    name = player["name"]

    target_presses = 200
    total_duration = 60
    rest_start = 25
    rest_duration = 10
    press_count = 0
    clear_line = "\033[K"                                  

    print(f"\n{GREEN}\tThe RAM Desert...{RESET}\n")
    time.sleep(1)
    print(f"{BLUE}Aladdin:{RESET} Hello Dora! Hello {name}! You have reached the RAM Desert!")
    input()
    print(f"{BLUE}Aladdin:{RESET} Here, everything is deleted every {RED}{total_duration}{RESET} seconds.")
    input()

    if "Turbo Sneakers" in player["backpack"]:             
        target_presses = 150
        print(f"{BLUE}Aladdin:{RESET} Whoa, are those Turbo Sneakers? The desert is shorter for you!")
        input()

    print(f"{BLUE}Aladdin:{RESET} To cross the RAM Desert, Dora has to run {target_presses} pixels in {total_duration} seconds.")
    input()
    print(f"\n{CYAN}Map:{RESET} You're in control. Every time you press the \"ENTER\" key, Dora runs over one pixel.")
    input()
    print(f"{CYAN}Map:{RESET} The desert is composed of {target_presses} pixels.")
    input()
    print(f"\n{BLUE}Aladdin:{RESET} Remember, if she fails to reach the end of the desert, she will be deleted forever!")
    input()

    # --- Decision 4: the speed hack ---
    print(f"{BLUE}Aladdin:{RESET} Psst... I can run a speed hack for you. Dora gets a head start.\n")
    print("\t1. No thanks, I'll run it myself")
    print("\t2. Use the speed hack (+50 pixel head start, -15% battery)")
    choice = ask_choice("\nYour choice: ", ("1", "2"))

    if choice == "2":
        press_count = 50
        player["battery"] -= 15
        player["connection"] -= 1                         
        print(f"\n{RED}Hack installed. -15 Battery. Battery: {player['battery']}%{RESET}")
        check_battery(player)
        input()
    else:
        player["connection"] += 1                          
        print(f"\n{GREEN}You turn it down. Aladdin shrugs: 'Suit yourself!'{RESET}")
        input()

    print(f"\n{GREEN}Starting in 10 seconds...{RESET}")
    time.sleep(10)
    flush_input()                                         
    print(f"{GREEN}\nGO!\n{RESET}")
    print("\nTap \"Enter\"!\n")
    start_time = time.time()

    while True:
        elapsed = time.time() - start_time

        if press_count >= target_presses:
            print(f"\n\n{CYAN}Map:{RESET} Dora reached the end of the desert!")
            break

        if elapsed >= total_duration:
            print(f"\n\n{CYAN}Map:{RESET} Dora is deleted forever")
            you_lose_banner()
            sys.exit()

        is_resting = rest_start <= elapsed < (rest_start + rest_duration)

        if is_resting:
            remaining_rest = int((rest_start + rest_duration) - elapsed)
            print(f"\r{RED}Dora is catching her breath... Time left: {remaining_rest}s | Pixels: {press_count}/{target_presses}{RESET}{clear_line}", end="", flush=True)
            flush_input()                                  
            time.sleep(0.05)
            continue

        remaining_time = int(total_duration - elapsed)
        print(f"\rTime left: {remaining_time}s | Pixels: {press_count}/{target_presses}{clear_line}", end="", flush=True)

        if msvcrt.kbhit():
            key = msvcrt.getch()
            if key in (b'\r', b'\n'):
                press_count += 1

        time.sleep(0.01)

    time.sleep(0.5)                                         
    flush_input()                                         
    print("")
    check_exit()

    #Level 4 (final level) pag nakarating ka dito, edi ikaw na magaling
    
def riddle_challenge(player, riddles, has_chip):
    """Ask every riddle. Each wrong answer shows the next clue and costs 10 battery."""
    for i, r in enumerate(riddles, 1):
        print(f"\nRIDDLE {i}\n")
        print(r["question"])

        clues_shown = 0
        if has_chip:
            print(f"\n{CYAN}Wisdom Chip (free):{RESET} {r['clues'][0]}")
            clues_shown = 1

        mistakes = 0
        while True:
            guess = ""
            while not guess:                               
                guess = input("\nYour answer: ").strip().lower()
                if not guess:
                    print("Answer cannot be empty! Please type a response.")

            if any(accepted_ans == guess or accepted_ans in guess.split() for accepted_ans in r["accepted"]):
                print(f"\n{MAGENTA}Screen Portal Troll:{RESET} Brilliant!\n")
                if mistakes == 0:
                    player["connection"] += 1              
                break

            mistakes += 1
            player["battery"] -= 10                        
            if clues_shown < len(r["clues"]):
                print(f"\n{MAGENTA}Screen Portal Troll:{RESET} Wrong! Here is a clue... -10 Battery. Battery: {player['battery']}%")
                print(f"{MAGENTA}Screen Portal Troll:{RESET} {r['clues'][clues_shown]}")
                clues_shown += 1
            else:
                print(f"\n{MAGENTA}Screen Portal Troll:{RESET} Wrong! No clues left... -10 Battery. Battery: {player['battery']}%")
            check_battery(player)

def troll_fight(player):
    """Boss battle against the Screen Portal Troll. Dora's battery is her health."""
    troll_hp = 100

    print(f"\n{MAGENTA}Screen Portal Troll:{RESET} Hah! Let's see what you've got!")
    input()

    while troll_hp > 0:
        print(f"\n{MAGENTA}Troll HP: {troll_hp}{RESET}   |   Battery: {player['battery']}%")
        print("\t1. Attack")
        options = ["1"]
        if "Shield Leaf" in player["backpack"]:
            print("\t2. Raise a Shield Leaf (blocks the troll's next hit)")
            options.append("2")
        if "Binary Key" in player["backpack"]:
            print("\t3. Use the Binary Key (unlocks the troll's weak spot: 50 damage)")
            options.append("3")
        move = ask_choice("\nYour move: ", tuple(options))

        shield_up = False
        if move == "1":
            damage = random.randint(15, 25)                
            troll_hp -= damage
            print(f"\n{GREEN}Dora strikes the troll for {damage} damage!{RESET}")
        elif move == "2":
            player["backpack"].remove("Shield Leaf")        
            shield_up = True
            print(f"\n{GREEN}Dora raises a Shield Leaf!{RESET}")
        else:
            player["backpack"].remove("Binary Key")         
            troll_hp -= 50
            print(f"\n{GREEN}The Binary Key clicks into the troll's code! 50 damage!{RESET}")

        if troll_hp <= 0:
            break                                         

        if shield_up:
            print(f"{CYAN}The shield absorbs the troll's attack!{RESET}")
        else:
            hit = random.randint(5, 12)
            player["battery"] -= hit
            print(f"{RED}The troll smashes Dora for {hit} damage! Battery: {player['battery']}%{RESET}")
            check_battery(player)

    print(f"\n{MAGENTA}Screen Portal Troll:{RESET} Impossible... you've deleted me!")
    input()

def level_4(player):
    """Level 4: The Screen Portal. Answer the troll's riddles or fight it, then choose how to leave."""
    name = player["name"]
    has_chip = "Wisdom Chip" in player["backpack"]          

    riddles = [
        {
            "question": "I am a mirror that reflects no face, yet I show you exactly who you are.\nI can travel across oceans in a split second through a screen,\nbut I feel warmest when we are sitting in the same room. What am I?",
            "accepted": ["conversation", "friend", "friendship", "deep friendship", "talk", "chat"],
            "clues": [
                "Clue 1: It involves exchanging thoughts and words.",
                "Clue 2: It is something you have with a close companion.",
                "Clue 3: It begins when one person says 'Hello' and another listens.",
            ],
        },
        {
            "question": "Divide me, and I grow stronger. Share me, and I cost you nothing\nbut enrich everyone who holds me. If you keep me locked away\nonly for yourself, I wither and disappear. What am I?",
            "accepted": ["kindness", "affection", "human affection", "love", "compassion"],
            "clues": [
                "Clue 1: A simple smile or helping hand can express it.",
                "Clue 2: It is a warm, caring feeling or action directed toward others.",
                "Clue 3: It is the opposite of cruelty or selfishness.",
            ],
        },
        {
            "question": "I am a fabric woven without any cloth, stitched together by late-night talks,\nshared tears, and quiet understanding. I am easily torn by neglect,\nbut when mended carefully, I become stronger than before. What am I?",
            "accepted": ["relationship", "bond", "trust", "bond of trust", "connection"],
            "clues": [
                "Clue 1: It is the invisible link that connects two people together.",
                "Clue 2: It relies heavily on loyalty and keeping promises.",
                "Clue 3: It takes time to build, but a single lie can break it.",
            ],
        },
    ]

    print(f"\n{CYAN}Map:{RESET} Congratulations! Dora has reached the final and most important level of this journey.")
    input()
    print(f"{CYAN}Map:{RESET} All thanks to you, {name}")
    input()
    print(f"\n{YELLOW}Dora:{RESET} I can see the Screen Portal!")
    input()
    print(f"\t{GREEN}The Screen Portal...{RESET}\n")
    time.sleep(1)
    print(f"{MAGENTA}Screen Portal Troll:{RESET} Not so fast!! ")
    input()
    print(f"{MAGENTA}Screen Portal Troll:{RESET} I am the troll who guards this portal. Nobody passes unless I say so.")
    input()
    print(f"{MAGENTA}Screen Portal Troll:{RESET} Answer my 3 riddles... or fight me.\n")
    print("\t1. Answer the riddles (every clue costs 10% battery)")
    print("\t2. Fight the troll")
    choice = ask_choice("\nYour choice: ", ("1", "2"))

    if choice == "1":
        print(f"\n{CYAN}Map:{RESET} A wise choice. But remember, every clue drains 10% of Dora's battery.")
        input()
        if has_chip:
            print(f"{CYAN}Map:{RESET} Your Wisdom Chip is glowing! You will get a free clue before each riddle.")
            input()
        riddle_challenge(player, riddles, has_chip)
    else:
        player["connection"] -= 1                        
        print(f"\n{CYAN}Map:{RESET} Brace yourself, {name}!")
        input()
        troll_fight(player)

    print(f"\n{MAGENTA}Screen Portal Troll:{RESET} Impressive... the way home is open.")
    input()
    print(f"{CYAN}Map:{RESET} This is it, Dora. But look, a shiny button just appeared.\n")
    print("\t1. Step through the portal and go home")
    print("\t2. Press the button: \"Play one more game\"")
    choice = ask_choice("\nYour choice: ", ("1", "2"))

    if choice == "1":
        player["connection"] += 1
        print(f"\n{GREEN}Dora takes a deep breath and steps into the light...{RESET}")
    else:
        player["connection"] -= 2
        player["battery"] -= 10
        print(f"\n{RED}Just one more game... then one more... (-10 Battery){RESET}")
        print("It takes Dora a long while to remember why she wanted to leave.")
        check_battery(player)
    input()

    you_win_banner()

def instructions():
    """Explain how to play. The backstory is shown separately by intro()."""
    sections = [
        ("YOUR MISSION", [
            "Guide Dora through 4 levels so she can reach the Screen Portal.",
            "Every level is a different challenge. Think carefully before you act.",
        ]),
        ("CONTROLS", [
            "Press Enter to continue the conversation.",
            "Type the number of an option (like 1 or 2) to make a choice.",
            "Type your answer when a puzzle or riddle asks for one.",
            "Level 3 is a race. You will have to tap Enter as fast as you can.",
        ]),
        ("BATTERY", [
            "Dora's battery is her health. It starts at 100%.",
            "Wrong answers, clues, searching, bad choices, and fights drain it.",
            "If it reaches 0%, Dora shuts down and the game is over.",
            "Battery Packs found along the way restore some of it.",
        ]),
        ("BACKPACK", [
            "Items you find or earn are kept in your Backpack.",
            "Some items protect you, and some are not useful at all.",
            "Crucial items are marked when you find them. They help in later levels.",
        ]),
        ("YOUR CHOICES MATTER", [
            "Some decisions change the story, and Dora's journey has more than one ending.",
            "Shortcuts are tempting, but they always come with a price.",
        ]),
        ("TIPS", [
            "Play in a wide terminal window so the text lines up.",
            "Listen to Map. It will guide you through every level.",
        ]),
    ]

    print(f"\n{BLUE}{'=' * 82}{RESET}")
    print(f"{BLUE}{'HOW TO PLAY':^82}{RESET}")
    print(f"{BLUE}{'=' * 82}{RESET}")

    for title, lines in sections:                  
        print(f"\n{YELLOW}{title}{RESET}")
        for line in lines:
            print(f"\t{line}")
            time.sleep(.2)                        
        time.sleep(.5)                            

    print(f"\n{GREEN}Press Enter to start the game.{RESET}")

GOOD_ENDING_MIN = 7          
NEUTRAL_ENDING_MIN = 1       


def print_ending(title, lines, hint=""):
    """Show an ending: its title, then each line in green, then an optional hint."""
    time.sleep(3)
    print(f"\n{MAGENTA}{title:^82}{RESET}\n")
    for line in lines:
        print(f"{GREEN}\t{line}{RESET}")
        time.sleep(2)

    time.sleep(1)
    if hint:                                        
        print(f"\n{YELLOW}\t{hint}{RESET}")
    print(f"\n{GREEN}\tThank you for playing our game!{RESET}\n")
    time.sleep(4)

def good_ending():
    print_ending("ENDING 1 OF 3: RECONNECTED", [
        "Congratulations! You helped Dora get out of the Digital World.",
        "Today, gadgets are everywhere.",
        "Everything feels so easy to access",
        "with a click, tap and scroll.",
        "Nothing seems impossible when you are connected to the internet.",
        "But sometimes, the best way to connect is to disconnect.",
    ])

def neutral_ending():
    print_ending("ENDING 2 OF 3: HALF CONNECTED", [
        "Dora made it out of the Digital World, thanks to you.",
        "But part of her is still glancing back at the screen.",
        "She answers her family now... in between notifications.",
        "Some doors are easier to leave than to close.",
    ], "Can you help her disconnect for good? Try again.")

def bad_ending():
    print_ending("ENDING 3 OF 3: STILL LOGGED IN", [
        "The light flickered... and went dark.",
        "Dora's hand slipped away from the portal.",
        "Inside the gadget, the games kept loading, one after another.",
        "Outside, her family kept calling her name.",
    ], "Every ending can be rewritten. Try again.")

def play_ending(player):
    """Pick the ending from the hidden connection score and play it."""
    score = player["connection"]
    if score >= GOOD_ENDING_MIN:
        good_ending()
    elif score >= NEUTRAL_ENDING_MIN:
        neutral_ending()
    else:
        bad_ending()
    
def run_levels(player):
    """Play the four levels in order. Each level reads and updates the same player dictionary."""
    level_1(player)
    level_2(player)
    level_3(player)
    level_4(player)







banner()
select = menu()                

if select == "1":
    player = game_start()
    run_levels(player)
    play_ending(player)
elif select == "2":
    instructions()
    input()
    player = game_start()
    run_levels(player)
    play_ending(player)