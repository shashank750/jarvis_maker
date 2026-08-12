import time

from automation.mouse_control import (move_mouse,left_click)

print("Move to a safe area...")

time.sleep(5)

print(move_mouse(500,300))
print(left_click())