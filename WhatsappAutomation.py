import pyautogui as pygui
import time
import pyperclip
from DbConnection import numbers, onWhatsapp, notOnWhatsapp, updateDB, printing_lists
from ImageLocations import CrossLocation, SearchBarLocation

with open("Message.txt", "r", encoding="utf-8") as file:
    msg = file.read()

print(f"Message: {msg}")

# functions 
def is_image_present(image_path, confidence=0.7):
    print("Inside Is_image_Present function. Let's see what's the result is...")
    try:
        location = pygui.locateOnScreen(image_path, confidence=confidence)
        print("LoCaTiOn of iMaGe is: ", location)
        return location is not None
    except pygui.ImageNotFoundException:
        return False
    
contacts = numbers
print(f"Total number of contacts are: {len(contacts)}")
time.sleep(2)

pygui.press('win')
time.sleep(.3)
pygui.write('whatsapp', interval=.15)
time.sleep(.3)
pygui.press('enter')
time.sleep(2)

# Locations
searchBar = SearchBarLocation()
pygui.click(pygui.center(searchBar), interval=.4)
time.sleep(2)
cross=CrossLocation()

time.sleep(3)
contacts = ["9369242751", "8962589175"]
for contact in contacts:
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
        pygui.write("Hello ", interval=.03)
        pyperclip.copy("😊")
        pygui.hotkey('ctrl', 'v')
        pygui.write(" Shreyas here.", interval=.03)
        # pygui.write(msg, interval=.03)
        # pygui.press('enter')
        time.sleep(.3)
    time.sleep(2)


pygui.click(pygui.center(cross), interval=.2)
pygui.hotkey('Alt', 'F4')

# printing_lists()

# time.sleep(.5)

# updateDB()



