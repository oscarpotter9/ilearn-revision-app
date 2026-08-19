
import pygame
from pygame import image, display

from scripts.gui import GUI

class TopicSelectorPageGUI(GUI):
    '''
    This class is used to make the graphical changes to screen, including:
        - Displaying selected and uselected topic buttons
        - Displaying the unit files.
        - Loading background.
    '''
    def __init__(self, buttons, surface):
        self.surface = surface
        self.backgroundImage = image.load(r'Images\Backgrounds\topic_selector_background.png') # Background image of the topic selector page.
        self.buttons = buttons # Buttons dictionary of the topic selector page. Contiains Button objects.
        
        # File images to be displayed when the user left-clicks a unit button.
        self.files = {'1.1': image.load(r'images\objects\file1-1.png'), 
                      '1.2': image.load(r'images\objects\file1-2.png'), 
                      '1.3': image.load(r'images\objects\file1-3.png'), 
                      '1.4': image.load(r'images\objects\file1-4.png'), 
                      '1.5': image.load(r'images\objects\file1-5.png'), 
                      '2.1': image.load(r'images\objects\file2-1.png'),
                      '2.2': image.load(r'images\objects\file2-2.png'), 
                      '2.3': image.load(r'images\objects\file2-3.png')}
        
        self.topicButtonFont = pygame.font.SysFont('courier new', 24, True) # Font of the text on the topic buttons.
        self.selectAllFont = pygame.font.SysFont('courier new', 48, True) # Font of the text of 'select all' buttons.
        
    def topicButton(self, colour, text, x, y):
        '''
        This method is used to provide the TopicButton objects with the appropriate data to be instantiated.
        'x', 'y' --> coordinates where the button is to be displayed. Integer data type.
        'colour' --> RGB code for the colour of the topic button. Tuple data type.
        'text' --> text to be displayed on the topic button. String data type.
        '''
        radius = 35 # Radius of round edges of the topic button 
        
        c1X, c1Y = x+radius, y+radius # Centre coordinates of the left edge.
        c2X, c2Y = c1X+635, c1Y # Centre coordinates of the right edge.
        
        circle1 =   self.surface, colour, (c1X, c1Y), radius # Data required to render the left circle.
        circle2 =   self.surface, colour, (c2X, c2Y), radius # Data required to render the righ circle.
        rectangle = self.surface, colour, pygame.Rect(x+radius, y, 631, 70) # Data required to render the main bodt of the button.
        textSurface = self.topicButtonFont.render(text, True, (0,0,0)) # Text surface object, used to render the text of the topic button.
        
        return [circle1, circle2, rectangle, textSurface]
    
    def selectAllFromUnit(self, colour, text, x, y):
        '''
        This method is used to provide the TopicButton object 'select all' with the appropriate data to be instantiated.
        'x', 'y' --> coordinates where the button is to be displayed. Integer data type.
        'colour' --> RGB code for the colour of the topic button. Tuple data type.
        'text' --> text to be displayed on the topic button. String data type.
        '''
        radius = 35 # Radius of round edges of the topic button 
        
        c1X, c1Y = x+radius, y+radius # Centre coordinates of the left edge.
        c2X, c2Y = c1X+346, c1Y # Centre coordinates of the right edge.
        
        circle1 =   self.surface, colour, (c1X, c1Y), 35 # Data required to render the left circle.
        circle2 =   self.surface, colour, (c2X, c2Y), 35 # Data required to render the righ circle.
        rectangle = self.surface, colour, pygame.Rect(x+radius, y, 350, 70) # Data required to render the main bodt of the button.
        textSurface = self.selectAllFont.render(text, True, (0,0,0)) # Text surface object, used to render the text of the topic button.
        
        return [circle1, circle2, rectangle, textSurface]
        
    def loadFile(self, currentTopics, buttons, unit):
        '''
        This method is called when the user left-clicks a unit button.
        This method is responsible for displaying the image of the unit file onto the screen.
        'currentTopics --> Required by the 'displayTopicButtons' method to know which buttons to display as selected and unselected.
        '''
        self.surface.blit(self.files[unit], (0,0)) # Display the unit file.
        self.displayTopicButtons(currentTopics, buttons) # Display the topic buttons.
        
        # Redisplay the non-unit buttons as the unit buttons have already been displayed.
        for button, key in zip(self.buttons.values(), self.buttons.keys()): # For each button.
            if len(key) != 3: # If the button is not a unit button.
                self.surface.blit(button.unpressedImage, (button.blitX, button.blitY)) # Display the button.

        display.update()
        
    def displayTopicButtons(self, currentTopics, buttons):
        '''
        This method is responsible for displaying the topic buttons.
        'currentTopics' --> List that stores the users currently selected topics. Used to know which buttons to display as selected.
        '''
        for button in buttons: # For each button in the list of topic buttons.
            if button.getName() in currentTopics: # If the topic is currently selected.
                button.press(self.surface) # Display the button as selected.
            else: # If the topic code is current unselected.
                button.unpress(self.surface) # Display the button as unselected.
                
        display.update()
            
