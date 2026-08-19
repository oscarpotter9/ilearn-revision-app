
from pygame import display
import pygame

class Button: 
    '''
        - Handles button animations.
        - Determines whether a button has been clicked using hitboxes.
        - Displays buttons on screen.
    '''
    def __init__(self, method, blitX, blitY, left, top, right, bottom, unpressedImage, pressedImage, hitboxType = 'rect'):
        self.method = method # The method that is called when the button is left-clicked.
        self.left, self. top, self.right, self.bottom = left, top, right, bottom # Coordinates of the edges of the button, used to determine hit boxes.
        self.blitX, self.blitY = blitX, blitY # Coordinates of where to render the button images onto the screen.
        
        self.unpressedImage = unpressedImage # Image object of the button when it is not being pressed.
        self.pressedImage = pressedImage # Image object of the button when it is being pressed.
        
        self.hitboxType = hitboxType # Used by 'isClicked' method.

    def isClicked(self, x, y):
        '''
        This method is called by the 'manageEvents' method.
        Returns True if the user's mouse pointer is in the buttons hitbox.
        Otherwise, False.
        'x' and 'y' are the coordinates of the user's mouse pointer.
        '''
        if self.hitboxType == 'rect': # If the button is rectangular.
            return self.left < x < self.right and self.top < y < self.bottom # True if clicked, otherwise, False
        
        elif self.hitboxType == 'circle': # If ther button is a circle.
            radius = (self.right - self.left)//2 # Calculate the radius of the circle.

            # Calculate the coordinates of the centre of the circle.
            centreX = self.left + radius
            centreY = self.top + radius
            
            return (x-centreX)**2 + (y-centreY)**2 < radius**2 # True if clicked, otherwise, False
        
        elif self.hitboxType == 'select_topic': # If the button is the Select Topic button of the FlashCard Page.
            # Uses multiple line equations to define the hitbox.
            return  (x < 325 and
                    y < 190 and
                    y + x < 375 and
                    y - 0.4*x < 140) # True if clicked, otherwise, False

    def hold(self, surface):
        '''
        Carries out the button animation.
        Returns True if the users mouse pointer is still over the button at the point of release.
        Otherwise, False.
        '''
        pressed = True # This method is only called when the button has been clicked.
        self.press(surface) # Load the 'pressed' image on the screen

        while pressed: # Continue until the user releases their mouse button.
            for event in pygame.event.get(): # Get user events until their mouse button is up
                if event.type == pygame.MOUSEBUTTONUP:
                    x, y = pygame.mouse.get_pos() # Coordinates of user's mouse pointer.
                    self.unpress(surface) # Redsplay the 'unpressed' image
                    return self.isClicked(x, y) # Only carry out button method if the mouse cursor is still over the button
                
    def unpress(self, surface):
        '''
        Display the default, unpressed button image.
        '''
        surface.blit(self.unpressedImage, (self.blitX, self.blitY))
        display.update()
        
    def press(self, surface):
        '''
        Display the pressed image of the button image.
        '''
        surface.blit(self.pressedImage, (self.blitX, self.blitY))
        display.update()
      
