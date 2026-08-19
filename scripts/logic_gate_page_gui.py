
import os

# Third-party libraries
import pygame # Used for graphics rendering
from pygame import display, image

from scripts.gui import GUI # Custom made GUI class used for displaying background and buttons.

class LogicGatePageGUI(GUI):
    '''
     LMCGUI Class
        - Inherits from the base GUI class.
        - Manages graphical rendering for the Logic Gate Page.
        - Handles display elements such as, drawing and prompts.
    '''
    def __init__(self, buttons, surface):
        
        self.surface = surface
        self.backgroundImage = image.load(r'images\backgrounds\logic_gate_background.png') # Pygame image object of background.
        self.drawBoxImage = image.load(r'images\objects\draw_box.png') # Pygame image object of the draw box. Used to clear the users drawing.
        self.tick = image.load(r'images\objects\tick.png') # Big green tick, used to indicate that the user is correct.
        self.cross = image.load(r'images\objects\cross.png') # Big red cross, used to indicate that the user is incorrect.
        
        self.buttons = buttons # Dictionary of buttons. Allows the class to display them onto the screen iteratively.
        
        self.promptFont = pygame.font.SysFont('courier new', 48) # Pygame font object used for prompting the user to draw each logic gate.
        self.promptCover = pygame.Rect((330, 80), (560, 200)) # Used to cover the previously displayed prompt.
        self.imageRect = pygame.Rect((341, 333), (565, 330)) # Used to save the users drawing so that it can be checked.
        
        self.drawBoxHitbox = (343, 330, 916, 680) # Left, top, right, bottom.
        
    def displayPrompt(self, gate):
        '''
        Displays the new logic gate prompt to the user.
        '''
        if gate in ('And', 'Or'): # 'And' an 'Or' start with vowels. 'an' must come before them.
            text = f'Draw an {gate} Gate.'
        else: # 'Not' starts with a consonants.
            text = f'Draw a {gate} Gate.' 
            
        pygame.draw.rect(self.surface, (255, 255, 255), self.promptCover) # Cover the previously displayed prompt.
        textSurface = self.promptFont.render(text, True, (0,0,0)) # Create new prompt object.
        self.surface.blit(textSurface, (350, 150)) # Render the prompt onto the screen.
        display.update() # Update the display.
        
    def inDrawBox(self, x, y):
        '''
        'x' and 'y' are the cooridnates of the users mouse pointer.
        This method returns True if the users mouse is currently in the draw box,
        otherwise, it returns False.
        '''
        left, top, right, bottom = self.drawBoxHitbox
        return left < x < right and top < y < bottom

    def displayInk(self, prevX, prevY, x, y):        
        '''
        This method is responsible for rendering the users drawing onto the screen.
        Displays a line between the current and previous position of the mouse pointer.
        'x' and 'y' are the current mouse pointer coordinates.
        'prevX' and 'prevY' are the previous mouse pointer coordinates.
        '''
        if self.inDrawBox(x, y): # To draw the circle, the current mouse pointer coordinates must be inside the draw box.
            pygame.draw.circle(self.surface, (0,0,0), (x, y), 10) # Draw the black circle.
            if self.inDrawBox(prevX, prevY): # To draw the line between the two positions. The previous position must also be in the draw box.
                pygame.draw.line(self.surface, (0,0,0), (prevX, prevY), (x, y), width=20)
            display.update() # Update the display.
                
    def redo(self):
        # Display the draw box over the drawing to hide it.
        self.surface.blit(self.drawBoxImage, (331, 318))
        display.update()

    def saveUserDrawing(self):
        # Save the drawing to be used by the LogicGateChecker object.
        logicGateSurface = self.surface.subsurface(self.imageRect)
        os.remove(r'images\temp\user_logic_gate.png')
        image.save(logicGateSurface, r'images\temp\user_logic_gate.png')
        
    def mark(self, correct):
        '''
        'correct' --> Boolean value that specifies if the users drawing is correct or not.
        This method displays a tick or a cross for 1 second depending on the value of 'corrrect'.
        '''
        if correct:
            self.surface.blit(self.tick, (331, 318)) # Display the tick on screen.
        else:
            self.surface.blit(self.cross, (331, 318)) # Display the cross on screen.
        display.update()
        pygame.time.delay(1000) # Wait for 1 second
        self.surface.blit(self.drawBoxImage, (331,318)) # Hide the tick and cross again.
        display.update()
        
    def draw(self):
        '''
        This method is called when the user left-clicks inside the draw box.
        Displays black pixels underneath the users mouse pointer until the user releases the mouse button.
        '''
        drawing = True
        while drawing: # Repeatedly display ink until the user releases the mouse button.  
            x, y = pygame.mouse.get_pos() # Coordinates of the mouse pointer.
            for event in pygame.event.get(): # Loop through each event.
                
                if event.type == pygame.MOUSEBUTTONUP: # If the user has released the mouse button.
                    drawing = False # Break out of loop.
                   
                elif event.type == pygame.MOUSEMOTION: # If the user has moved their mouse.
                    prevX, prevY = x, y
                    x, y = pygame.mouse.get_pos()
                    self.displayInk(prevX, prevY, x, y) # Display black pixels underneath the users mouse pointer.
