'''
This script is the script to be executed to use the program. This script is responsible for switching between the pages.
When a page's game loop is broken from, the run method returns the next 'currentPage', which is used to determine which page to be called next.
'''

import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Import pygame for graphics, window creation and event handling
import pygame

# Custom modules
from scripts.main_menu_page import MainMenuPage # Class responsible for running the Main Menu Page
from scripts.lmc_page import LMCPage # Class responsible for running the Little Man Computer Page
from scripts.flash_card_page import FlashCardPage # Class responsible for running the Flash Card Page
from scripts.logic_gate_page import LogicGatePage # Class responsible for running the Logic Gate Page
from scripts.gui import GUI

def main():
    '''
    The procedure contains the main game loop of the program.
    When the None is returned by any 'run' method, the loop is broken from and the program is terminated.
    Otherwise, the program switches to another page.
    '''
    pygame.init() # Initialise pygame for event handling, image rendering and window object creation
    pygame.font.init() # Initialise font module of pygame for text rendering
    gui = GUI()
    gui.loadBackground()
    
    # Dictionary used for to store each page class
    # Maps currentPage onto corresponding page class
    pages = {
        'main menu page': MainMenuPage(gui.getSurface()),
        'logic gate page': LogicGatePage(gui.getSurface()),
        'flash card page': FlashCardPage(gui.getSurface()),
        'lmc page': LMCPage(gui.getSurface()),
        }

    currentPage = 'main menu page' # The program starts on the main menu page
    
    while currentPage is not None: # Exit program when currentPage is None
        '''
        Use dictionary to find the correct class to be instantiated as the new page
        Call 'run' method of the class
        'run' method returns the next page to be called
        '''
        currentPage = pages[currentPage].run(currentPage) # Switch to next page

# Ensures that 'main()' runs only when the script is executed directly,
# and not when it is imported as a module in another program.
if __name__ == '__main__':
    main()

pygame.quit()
