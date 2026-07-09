import pyautogui
import time
import pyperclip

# Step 1: Click on the chrome icon at coordinates (1639, 1412)
pyautogui.click(1639, 1412)
time.sleep(1)  # Wait for 1 second to ensure the click is registered

# Step 2: Drag the mouse from (992, 207) to (2280, 1268) to select the text
pyautogui.moveTo(992, 207)
pyautogui.dragTo(2208, 12, duration=1.0, button='left')  # Drag for 1 second

# Step 3: Copy the selected text to the clipboard
pyautogui.hotkey('ctrl', 'c')
time.sleep(1)  # Wait for 1 second to ensure the copy command is completed
pyautogui.click(1994, 281)  # Click to ensure the copy command is executed

# Step 4: Retrieve the text from the clipboard and store it in a variable
text = pyperclip.paste()

# Print the copied text to verify
print(text)