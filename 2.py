import time
import sys

# Colours
PINK = "\033[38;5;147m"
PURPLE = "\033[38;5;175m"
BLUE = "\033[38;5;180m"
YELLOW = "\033[38;5;168m"
RESET = "\033[0m"
BOLD = "\033[1m"


def typing(text, colour, speed=0.06):
    for char in text:
        sys.stdout.write(BOLD + colour + char + RESET)
        sys.stdout.flush()
        time.sleep(speed)
    print()


typing("Maine toh dheere se...", PINK)
time.sleep(0.4)

typing("neendon ke dhaage se...", PURPLE)
time.sleep(0.4)

typing("baandha hai khwaab ko tere...", BLUE)
time.sleep(0.4)

typing("Main na jahan chaahoon...", YELLOW)

typing("na aasmaan chahoon...", PINK)
time.sleep(0.4)

typing("aaja hisse mein tu mere...", PURPLE)