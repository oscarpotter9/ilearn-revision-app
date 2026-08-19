
import pygame
from pygame import display, image # Pygame module used for graphics

class GUI:
    '''
    Base class of the GUI classes of the other pages.
    '''
    def __init__(self):
        self.width, self.height = 1275, 797 # Width and height of the window object.
        self.surface = display.set_mode((self.width, self.height)) # Create window object.
        pygame.display.set_caption("iLearn")
        pygame.display.set_icon(image.load(r"images\icons\il_icon.png"))
        self.backgroundImage = image.load(r"images\backgrounds\background.png")
        self.buttons = {} # No buttons
        
    def loadBackground(self):
        '''
        Display the background onto the window.
        '''
        self.surface.blit(self.backgroundImage, (0,0)) # Render the background
        display.update()

    def loadButtons(self):
        '''
        Load each button in the window.
        '''
        for button in self.buttons.values(): # For each button object.
            button.unpress(self.surface)# Render the button.
        display.update()
            
    def getSurface(self):
        return self.surface
