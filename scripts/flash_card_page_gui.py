
# Third-party libraries
import pygame
from pygame import image, display

from scripts.gui import GUI # Custom made graphics module.

class FlashCardPageGUI(GUI):
    '''
    LMCGUI Class
        - Inherits from the base GUI class.
        - Manages graphical rendering for the Flash Card Page.
        - Handles display elements such as flashcards and score buttons.
    '''
    def __init__(self, buttons, scoreButtons, surface):
        self.surface = surface
        self.backgroundImage = image.load(r'images\backgrounds\flashcard_background.png') # Pygame image object of a the flash card page background.
        self.flashCardImage = image.load(r'images\objects\flashcard.png') # Pygame image object of blank flashcard.
        
        self.buttons = buttons # Dictionary of Button objects.
        self.scoreButtons = scoreButtons # List of ScoreButton objects.
        
        self.topicCodeFont = pygame.font.SysFont('courier new', 72, True) # Pygame font object of the topic code.
        
        self.topicCodeCoordinates = (520, 177) # Coordinates to display the topic code of the flashcard.
        self.bodyTextCoordinates = (293, 340) # Coordinates to display the first character of the body text.
        self.distanceBetweenLines = 48 # Vertical distance between the lines of the flashcards, measured in pixels.
        
    def displayScore(self, score):
        '''
        Displays the each score button.
        'score' represents the score given to the current flashcard.
        The corresponding score button is displayed as pressed.
        '''
        score = int(score)
        count = 0
        for button in self.scoreButtons: # Loop through each score button.
            if count == score:
                button.press(self.surface)
            else:
                button.unpress(self.surface) # Display the score button unpressed.  
            count += 1
    
    def getTextSurfaceList(self, text, fontSize=36):
        '''
        This method splits the string, text into a list of lines that will fit on the flashcard,
        without cutting any word off (new lines can only be made on spaces).
        If too many lines are made, recursively call itself with a smaller font size.
        '''
        maxLineLength = 1120//fontSize # Calculate the number of characters that fit in the line.
        remainingText = text # Store text seperatelt, in case of recursive call.

        lineList = [] # List of lines to be added to.
        while len(remainingText) > maxLineLength: # Whilst an overflow will occur
            line = remainingText[:maxLineLength] # Next line of the text.
            remainingText = remainingText[maxLineLength:] # Remove line from text.
            while remainingText[0] != " ": # While the space is not found.
                remainingText = line[-1] + remainingText # Return final character back to the start of text
                line = line[:-1] # Remove final character 
            remainingText = remainingText[1:] # Once the space is found, remove leading space.
            lineList.append(line) # Add to the list of lines
        lineList.append(remainingText) # Add the final line to the list of lines

        if len(lineList) > 6: # If six lines were created.
            return self.getTextSurfaceList(text, fontSize - 2) # Recursively call the method again, using a smaller font size.
        else: 
            return lineList, fontSize 

    def displayBody(self, label, text):
        '''
        Displays the question or answer on the flashcard.
        'label' --> 'Question: ' or 'Answer: '
        'text' --> The text to be displayed.
        '''
        lineList, fontSize = self.getTextSurfaceList(label + text) # Get the list of lines to be displayed.
        
        bodyFont = pygame.font.SysFont('courier new', fontSize, False) # Pygame font object that is not bold.
        labelFont = pygame.font.SysFont('courier new', fontSize, True) # Pygame font object that is bold.
            
        x, y = self.bodyTextCoordinates[0], self.bodyTextCoordinates[1]-fontSize # Coordinates of first line to be displayed to. 
        firstY = y
        for line in lineList: # Loop through each line in the lineList.
            lineSurface = bodyFont.render(line, True, (0,0,0)) # Render the line.
            self.surface.blit(lineSurface, (x, y)) # Display the line.
            y += self.distanceBetweenLines # Next line y coordinate.
                
        # Display the bold label over the text.
        labelSurface = labelFont.render(label, True, (0,0,0))
        self.surface.blit(labelSurface, (x, firstY)) 
            
    def displayText(self, flashCard):
        '''
        This method displays the text of the flashcard. 
        Including the topic code, label and actual question or answer.
        '''
        self.surface.blit(self.flashCardImage, (237, 166)) # Covers the previous flashcard with empty flashcard image.

        topicCode = '.'.join(flashCard.topicCode) # Converts topic code into a string of digits seperated by '.'.
        
        topicCodeSurface = self.topicCodeFont.render(topicCode, True, (0,0,0)) # Create topic code object.
        self.surface.blit(topicCodeSurface, self.topicCodeCoordinates) # Display the topic code onto the screen.

        if flashCard.getSide() == 'question': # If the flashcard is on the question side.
            self.displayBody('Question: ',flashCard.getQuestion()) # Display the flashcard with leading 'Question: '
        elif flashCard.getSide() == 'answer': # If the flashcard is on the answer side.
            self.displayBody('Answer: ', flashCard.getAnswer()) # Display the flashcard with leading 'Answer: '

    def displayFlashCard(self, flashCard):
        '''
        This method is called whenever a change is made to the state of the current flashcard.
        e.g. new flashcard, flip flashcard.
        This displays the flashCard object provided.
        '''
        self.displayScore(flashCard.getScore()) # Displays the score that the flashcard has been given.
        self.displayText(flashCard) # Displays the text to be rendered on the flashcard.
        display.update()