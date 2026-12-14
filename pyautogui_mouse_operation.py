import pyautogui
import time

time.sleep(5)  # Wait for 5 seconds before starting the mouse operations
#Mouse Operations
#pyautogui.moveTo(100, 100, duration=1)  # Move the mouse to (100, 100) over 1 second

#pyautogui.click(100, 100)  # Click the mouse at (100, 100)
#pyautogui.rightClick(100, 100)
pyautogui.scroll(-500)  # Scroll up 500 units
time.sleep(5)
pyautogui.scroll(500)  # Scroll down 500 units
