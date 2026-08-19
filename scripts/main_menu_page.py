# pygame module used for graphics and event handling
import pygame
from pygame import image
import os
print("Current working directory:", os.getcwd())
# custom modules
from scripts.button import Button # Class used to display buttons, carry out button animations and call button methods
from scripts.gui import GUI # Class used for basic GUI operations (loading background and buttons). Base class for other GUI classes to be built off of

class MainMenuPage:
    '''
    MainMenuPage class
        - Collects user events in a game loop
        - Uses buttons to respond to determine which page to navigate to
        - Uses a custom GUI object to manage the graphical user interface
    '''
    def __init__(self, surface):
        '''
        'buttons' Dictionary
        
        Stores each button object that needs to be used by the Main Menu Page.
        Coordinates provided are used to determine button hit boxes and image rendering coordinates.
        Image objects provided are used to display buttons and carry out button animations.
        Button(method, blitX, blitY, left, top, right, bottom, unpressedImage, pressedImage, hitBoxType='rect')
        '''
        self.buttons = {
            'LMC':         Button(self.lmc, 426, 296, 426, 296, 848, 415, image.load(r'images\unpressed_buttons\lmc.png'), image.load(r'images\pressed_buttons\lmc.png')),
            'Flash Cards': Button(self.flashCards, 426, 429, 426, 429, 848, 548, image.load(r'images\unpressed_buttons\flash_cards.png'), image.load(r'images\pressed_buttons\flash_cards.png')),
            'Logic Gates': Button(self.logicGates, 426, 562, 426, 562, 848, 682, image.load(r'images\unpressed_buttons\logic_gates.png'), image.load(r'images\pressed_buttons\logic_gates.png')),
            'exit_button': Button(self.exitApp, 1197, 15, 1197, 15, 1259, 82, image.load(r'images\unpressed_buttons\exit.png'), image.load(r'images\pressed_buttons\exit.png'))
            }

        self.GUI = MainMenuGUI(self.buttons, surface) # GUI for the main menu page

    def exitApp(self):
        '''
        This method is called when the exit button is left-clicked.
        It sets currentPage to None, which causes the program to break from the Main Menu Page loop,
        and the main game loop, causing the program to terminate.
        '''
        self.currentPage = None
    
    def flashCards(self):
        '''
        This method is called when the Flash Cards button is left-clicked.
        It sets currentPage to 'flash card page', which causes the program to break from the Main Menu Page loop,
        and returns currentPage to the main game loop, which causes the program to open the Flash Cards Page.
        '''
        self.currentPage = 'flash card page'

    def logicGates(self):
        '''
        This method is called when the Logic Gates button is left-clicked
        It sets currentPage to 'logic gate page', which causes the program to break from the Main Menu Page loop,
        and returns currentPage to the main game loop, which causes the program to open the Logic Gates Page.
        '''
        self.currentPage = 'logic gate page'
        
    def lmc(self):
        '''
        This method is called when the LMC button is left-clicked
        It sets currentPage to 'lmc page', which causes the program to break from the Main Menu Page loop,
        and returns currentPage to the main game loop, which causes the program to open the LMC Page.
        '''
        self.currentPage = 'lmc page'

    def manageEvent(self, event, x, y):
        '''
        This method is responsible for responding to user events.
        The 'event' object contains information about the nature of the event.
        The 'x' and 'y' variables are integers that describe the position of the users mouse cursor on the window.
        '''
        if event.type == pygame.MOUSEBUTTONDOWN: # If the user has pressed a mouse button
            if event.button == 1: # If the mouse button is the left mouse button
                
                for button in self.buttons.values(): # Checks each button to determine if it has been left clicked
                    
                    # True if x and y coordinates lie within the button. 
                    # False if x and y coordinates lie outside of the button.
                    if button.isClicked(x, y): 
                        
                        # Carry out button animation and,
                        # Return True if the user's arrow cursor is still on the button
                        if button.hold(self.GUI.surface): 
                             button.method() # Carry out corresponding button action
                             break

    def setup(self):
        self.GUI.loadBackground()
        self.GUI.loadButtons()

    def run(self, currentPage):
        '''
        This method is responsible for carrying out the game loop, which processes each user event.
        The game loop is only broken out of when the user left-clicks a button that changes the value of the 'currentPage' attribute.
        Otherwise, the program continues to wait for user events.
        '''
        
        self.currentPage = currentPage
        self.setup()

        while self.currentPage == 'main menu page': # Break out of game loop when currentPage changes from 'main menu page'
            for event in pygame.event.get(): # Iterates through event queue, one event at a time
                x, y = pygame.mouse.get_pos() # 'x' and 'y' are coordinates of the arrow cursor
                self.manageEvent(event, x, y) # Respond to user event
                
        return self.currentPage # Returns the new current page, allowing the main function to determine which page to open next
        
class MainMenuGUI(GUI):
    '''
    MainMenuGUI Class
        - Inherits 'GUI' for basic window set up
        - Uses pygame to display visual changes in the window
        - Displays background in window
        - Displays buttons in window using the button dictionary
    '''
    def __init__(self, buttons, surface):
        self.surface = surface
        self.backgroundImage = image.load(r'Images\Backgrounds\main_menu_background.png') # Main Menu background image object
        self.buttons = buttons # buttons dictionary
        
