import sys, time

sys.stdout.write("\033[?1049h")  # switch to alternate screen (like vim/less do)
sys.stdout.write("\033[?25l")    # hide cursor

try:
    for i in range(30):
        sys.stdout.write("\033[2J")   # clear screen
        sys.stdout.write("hello!")
        sys.stdout.flush()
        time.sleep(0.1)
finally:
    sys.stdout.write("\033[?25h")    # show cursor again
    sys.stdout.write("\033[?1049l")  # back to normal screen, old content restored