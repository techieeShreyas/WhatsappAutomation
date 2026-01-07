import pyautogui as pg

def CrossLocation():
    cross = pg.locateOnScreen(
    'cross.png', confidence=0.9, grayscale=True
    )
    return cross

def SearchBarLocation():

    searchBar = pg.locateOnScreen(
    'SearchBar.png', confidence=0.8, grayscale=True
    )
    return searchBar

#