import pyautogui
import time

# Wait for 5 seconds
time.sleep(5)

# Type text in the active window
pyautogui.typewrite("Hello, World!", interval=0.1)

# Press Enter
pyautogui.press('enter')

# Take a screenshot
screenshot = pyautogui.screenshot()

# Save the screenshot
screenshot.save("final.png")

print("Program executed successfully!")
