
import pyautogui
import pyperclip
import time
import re
import os

from datetime import datetime
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

# ==========================================
# BBC NEWS DAILY REPORT AUTOMATION
# ==========================================

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 1

# Create output folder
output_folder = Path.cwd() / "BBC_Daily_Reports"
output_folder.mkdir(exist_ok=True)

# Date and time
now = datetime.now()
today = now.strftime("%Y-%m-%d")
date_time = now.strftime("%Y-%m-%d %H:%M:%S")

excel_file = output_folder / f"daily_report_{today}.xlsx"
screenshot_file = output_folder / f"bbc_report_{today}.png"

# ==========================================
# STEP 1: OPEN GOOGLE CHROME
# ==========================================

print("Step 1: Opening Google Chrome...")

pyautogui.hotkey("win", "r")
time.sleep(2)

pyperclip.copy("chrome")
pyautogui.hotkey("ctrl", "v")
pyautogui.press("enter")

time.sleep(6)

# ==========================================
# STEP 2: OPEN BBC WEBSITE
# ==========================================

print("Step 2: Opening BBC News...")

pyautogui.hotkey("ctrl", "l")

pyperclip.copy("https://www.bbc.com/")

pyautogui.hotkey("ctrl", "v")
pyautogui.press("enter")

time.sleep(15)

# ==========================================
# STEP 3: COPY BBC WEBSITE INFORMATION
# ==========================================

print("Step 3: Copying BBC webpage information...")

pyautogui.hotkey("ctrl", "a")
time.sleep(2)

pyautogui.hotkey("ctrl", "c")
time.sleep(3)

website_text = pyperclip.paste()

if not website_text.strip():
    raise Exception("Unable to copy BBC website information.")

# ==========================================
# STEP 4: EXTRACT 7 NEWS ITEMS
# ==========================================

print("Step 4: Extracting 7 news items...")

lines = website_text.splitlines()

excluded_words = [
    "sign in",
    "register",
    "homepage",
    "accessibility",
    "bbc sounds",
    "bbc iplayer",
    "advertisement",
    "privacy policy",
    "cookie policy",
    "terms of use",
    "contact the bbc",
    "follow bbc",
    "read more",
    "menu",
    "search"
]

news_items = []

for line in lines:

    line = re.sub(r"\s+", " ", line).strip()

    # Remove short and very long lines
    if len(line) < 20 or len(line) > 220:
        continue

    # Remove exact navigation labels
    if line.lower() in excluded_words:
        continue

    # Ignore text without alphabetic characters
    if not re.search(r"[A-Za-z]", line):
        continue

    # Remove duplicates
    if line.lower() in [x.lower() for x in news_items]:
        continue

    news_items.append(line)

    if len(news_items) == 7:
        break

if len(news_items) != 7:
    raise Exception(
        f"Only {len(news_items)} news items found. "
        "Refresh BBC and try again."
    )

print("\nBBC NEWS INFORMATION")

for i, item in enumerate(news_items, 1):
    print(f"{i}. {item}")

# ==========================================
# STEP 5: CREATE EXCEL WORKBOOK
# ==========================================

print("\nStep 5: Creating Excel workbook...")

# Create a new Excel workbook using Python
workbook = Workbook()

sheet = workbook.active
sheet.title = "BBC Daily News"

# Add headings
sheet.append([
    "Date & Time",
    "BBC News Information",
    "Comment"
])

# Add exactly 7 news items
for item in news_items:

    sheet.append([
        date_time,
        item,
        "News collected from BBC website."
    ])

# ==========================================
# STEP 6: FORMAT EXCEL WORKSHEET
# ==========================================

# Format heading row
for cell in sheet[1]:

    cell.font = Font(
        bold=True,
        color="FFFFFF",
        size=12
    )

    cell.fill = PatternFill(
        start_color="1F4E78",
        end_color="1F4E78",
        fill_type="solid"
    )

    cell.alignment = Alignment(
        horizontal="center",
        vertical="center"
    )

# Set column widths
sheet.column_dimensions["A"].width = 23
sheet.column_dimensions["B"].width = 85
sheet.column_dimensions["C"].width = 45

# Wrap news information
for row in sheet.iter_rows(min_row=2):

    for cell in row:

        cell.alignment = Alignment(
            vertical="center",
            wrap_text=True
        )

# Set row heights
for row_number in range(2, 9):
    sheet.row_dimensions[row_number].height = 45

# Add borders
thin_border = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin")
)

for row in sheet.iter_rows(
    min_row=1,
    max_row=8,
    min_col=1,
    max_col=3
):

    for cell in row:
        cell.border = thin_border

# Freeze heading row
sheet.freeze_panes = "A2"

# Save Excel workbook
workbook.save(excel_file)

print("Excel workbook created successfully!")

# ==========================================
# STEP 7: OPEN EXCEL WORKBOOK
# ==========================================

print("\nStep 6: Opening Microsoft Excel...")

# Open the completed workbook directly.
# This avoids relying on Excel's Home screen
# or its Blank Workbook button coordinates.

try:

    os.startfile(str(excel_file))

    print("Opening the BBC Daily Report in Excel...")

    time.sleep(15)

    # Maximize Excel window
    pyautogui.hotkey("win", "up")

    time.sleep(5)

except Exception as error:

    print("Excel opening error:", error)
    print("The Excel file has still been saved.")

# ==========================================
# STEP 8: TAKE SCREENSHOT
# ==========================================

print("\nStep 7: Taking Excel screenshot...")

time.sleep(3)

pyautogui.screenshot().save(str(screenshot_file))

# ==========================================
# STEP 9: FINAL OUTPUT
# ==========================================

print("\n====================================")
print("BBC DAILY REPORT COMPLETED")
print("====================================")

print("Total news items:", len(news_items))

print("Excel file:")
print(excel_file)

print("Screenshot file:")
print(screenshot_file)

print("\nAll tasks completed successfully!")
