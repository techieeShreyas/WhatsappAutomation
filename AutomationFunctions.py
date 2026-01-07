import pyautogui as pygui
import time
from PIL import Image
import win32clipboard
from io import BytesIO
from ImageLocations import CrossLocation, SearchBarLocation
import pyperclip

# functions 
def is_image_present(image_path, confidence=0.7):
    print("Inside Is_image_Present function. Let's see what's the result is...")
    try:
        location = pygui.locateOnScreen(image_path, confidence=confidence)
        print("LoCaTiOn of iMaGe is: ", location)
        return location is not None
    except pygui.ImageNotFoundException:
        return False

def copy_image_to_clipboard(image_path):
    image=Image.open(image_path)
    output=BytesIO()
    image.convert("RGB").save(output, "BMP")
    data=output.getvalue()[14:]

    output.close()
    win32clipboard.OpenClipboard()
    win32clipboard.EmptyClipboard()
    win32clipboard.SetClipboardData(win32clipboard.CF_DIB, data)
    win32clipboard.CloseClipboard()

def msgText():
    with open("Message.txt", "r", encoding="utf-8") as file:
        msg = file.read()
    return msg
