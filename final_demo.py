import pyautogui
import time
from datetime import datetime

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.5

print("Step 1: Open the chrome browser...")
time.sleep(2)

pyautogui.hotkey('win', 'r')
time.sleep(2)
pyautogui.typewrite('chrome\n', interval=0.1)
time.sleep(2)
pyautogui.press('enter')
time.sleep(5)

print("Step 2: Go to the website...")
time.sleep(2)
pyautogui.typewrite('https://www.accuweather.com/en/in/noida/3146227/weather-forecast/3146227\n', interval=0.1)
time.sleep(3)
pyautogui.press('enter')
time.sleep(5)

print("Step 3: Copy full data of the website...")
pyautogui.hotkey('ctrl', 'a', interval=0.1)
time.sleep(1)
pyautogui.hotkey('ctrl', 'c', interval=0.1)
time.sleep(1)

print("Step 4: Open the text editor and paste the data...")
pyautogui.hotkey('win', 'r', interval=0.1)
time.sleep(2)
pyautogui.typewrite('notepad\n', interval=0.1)
pyautogui.press('enter')
time.sleep(3)
pyautogui.hotkey('ctrl', 'v', interval=0.1)
time.sleep(2)
