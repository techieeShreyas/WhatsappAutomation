import pyautogui as pygui
import time
from PIL import Image
import win32clipboard
from io import BytesIO
from ImageLocations import CrossLocation, SearchBarLocation
import pyperclip

onWhatsapp=[]
notOnWhatsapp=[]

with open("Message.txt", "r", encoding="utf-8") as file:
    msg = file.read()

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

# program starts from here.
pygui.press('win')
time.sleep(.3)
pygui.write('whatsapp', interval=.15)
time.sleep(.3)
pygui.press('enter')
time.sleep(2)

# Locations
searchBar = SearchBarLocation()
pygui.click(pygui.center(searchBar), interval=.4)
time.sleep(1)
cross=CrossLocation()

flag=False

contacts = ["9369242751", "8962589175"]
for contact in contacts:
    flag=True
    print(f"Type of {contact} is: {type(contact)}")
    # click on cross
    pygui.click(pygui.center(cross), interval=.2)
    print(f"+91{contact}")
    #Searchbar
    pygui.click(pygui.center(searchBar), interval=.4)
    pygui.write(f"+91{contact}", interval=.25)
    time.sleep(1)
    pygui.click(382, 472, interval=.4)
    pygui.press('enter')
    time.sleep(1.5)

    # checking if contact exist ?
    if is_image_present("nochats.png"):
        print("Number doesn't exist on whatsapp")
        notOnWhatsapp.append(int(contact))
    else:
        print("Number exist on whatsapp")
        pygui.click(382, 472, interval=.4)
        pygui.press('enter')
        onWhatsapp.append(int(contact))
        # pygui.write("Hello ", interval=.03)
        # pyperclip.copy("😊")
        # pygui.hotkey('ctrl', 'v')
        # pygui.write(" Shreyas here.", interval=.03)
        pyperclip.copy(msg)
        pygui.hotkey("ctrl", "v")
        # pygui.write(msg, interval=.03)
        pyperclip.copy("😊")
        pygui.hotkey('ctrl', 'v')
        copy_image_to_clipboard("image.png")
        time.sleep(.2)

        pygui.hotkey("ctrl", "v")
        time.sleep(.8)
        pygui.press("enter")
        time.sleep(1)
    time.sleep(.7)

if flag:
    print("Program runs successfully.")
else:
    print("May be failed")

pygui.click(pygui.center(cross), interval=.2)   
pygui.hotkey('Alt', 'F4')


