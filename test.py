
    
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

name = "eman"

target_presses = 200
total_duration = 60
rest_start = 25
rest_duration = 10

press_count = 0

print(f"\t\n\n{GREEN}The RAM Desert...{RESET}\n")
time.sleep(1)
print(f"\n{BLUE}Alladdin:{RESET} Hello Dora!, Hello {name}! You have reached the RAM desert!")
input()
print(f"{BLUE}Alladdin:{RESET} Here, everything is deleted every {RED}60{RESET} seconds.")
input()
print(f"{BLUE}Alladdin:{RESET} To Cross the RAM Desert, Dora have to run {target_presses} pixel in {total_duration} seconds.")
input()
print(f"\n{CYAN}Map:{RESET} You're in control, evrytime you press the\"ENTER\" key, Dora run over one pixel.")
input()
print(f"{CYAN}Map:{RESET} The desert is composed of {target_presses} pixels.")
input()
print(f"\n{BLUE}Alladdin:{RESET} Remember that if she failed to reach the end of the desert, she will be deleted forever")
input()
print(f"\n{GREEN}Starting in 10 seconds...{RESET}")
time.sleep(10)

print(f"{GREEN}\nGO!\n{RESET}")
start_time = time.time()
while True:
    elapsed = time.time() - start_time

    if press_count >= target_presses:
        print(f"\n\n{CYAN}Map:{RESET} Dora reached the end of the desert!")
        break

    if elapsed >= total_duration:
        print(f"\n\n{CYAN}Map:{RESET} Dora is deleted forever")
        
        sys.exit()

    is_resting = rest_start <= elapsed < (rest_start + rest_duration)

    if is_resting:
        remaining_rest = int((rest_start + rest_duration) - elapsed)
        print(f"\r{RED}Dora is catching her breath... Time left: {remaining_rest}s | Pixels: {press_count}/{target_presses}{RESET} ", end="", flush=True)

        while msvcrt.kbhit():
            msvcrt.getch()

        time.sleep(0.05)
        continue

    remaining_time = int(total_duration - elapsed)
   
    print(f"\rTime left: {remaining_time}s | Pixels: {press_count}/{target_presses} Tap Enter!!!", end="", flush=True)

    if msvcrt.kbhit():
        key = msvcrt.getch()
        if key in (b'\r', b'\n'):
            press_count += 1

    time.sleep(0.01)

print("done")