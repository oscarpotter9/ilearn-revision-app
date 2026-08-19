
import pygame
from pygame import image, display

from scripts.gui import GUI # Genering GUI class.

class LMCGUI(GUI):
    '''
    LMCGUI Class
        - Inherits from the base GUI class.
        - Manages graphical rendering for the Little Man Computer (LMC).
        - Handles display elements like RAM, registers, text editor, and user input/output.
    '''
    def __init__(self, buttons, surface):
        '''
        Initialises the LMCGUI class, setting up necessary components.
        '''
        self.surface = surface
        self.buttons = buttons  # Store the buttons passed as input
        self.backgroundImage = image.load(r'Images\Backgrounds\lmc_background.png')  # Load the background image

        # Initialise code as an empty list of lists (represents text editor code)
        self.code = [[]]  
        
        self.registers = ['acc', 'pc', 'mar', 'cir', 'mdr'] # Register names in the order they appear in the graphical CPU

        # Fonts for the text editor, RAM, registers, and input and output boxes
        self.textEditorFont = pygame.font.SysFont('courier new', 16, True)  
        self.RAMFont = pygame.font.SysFont('courier new', 24, True)  
        self.registerFont = pygame.font.SysFont('courier new', 44, True)  
        self.ioFont = pygame.font.SysFont('courier new', 90, True)  
        
        self.distanceFromTop, self.distanceFromLeft = 15, 15 # Coordinates of top left of text editor.

        self.RAMX, self.RAMY = 734, 171  # Coordinates of first RAM cell

        self.inputRectX, self.inputRectY = 490, 156 # Coordinates of top-left corner of input rectangle
        self.inputRect = pygame.Rect((self.inputRectX, self.inputRectY), (190, 80)) # Rectangle used to hide the user input.
        self.inputPromptRect = pygame.Rect((480, 150), (210, 100)) # Rectangle used to prompt the user to make an input.
        
        self.cursorRect = pygame.Rect((15, 15), (1, 16))  

        self.outputX, self.outputY = 500, 270 # Coordinates of top-left corner of output rectangle
        self.outputRect = pygame.Rect((self.outputX, self.outputY), (190, 80)) # Rectangle used to hide the previously displayed output.

    def setCode(self, code):
        '''
        Set the code to be displayed in the text editor.
        '''
        self.code = code  # Store the code passed as input

    def threeDigits(self, d):
        '''
        Convert the input to a 3-digit string, padding with leading zeros if necessary.
        '''
        d = str(d)  # Convert the input to a string
        while len(d) < 3:  # Add leading zeros until the string length is 3
            d = '0' + d
        return d  # Return the formatted string

    def loadRAMCell(self, cell, address):
        '''
        Load and display a single RAM cell at a specific address.
        '''
        # Calculate the x and y position of the RAM cell on the display grid
        x = self.RAMX + (48 * (address % 10))
        y = self.RAMY + (58 * (address // 10))

        # Format the cell value as a 3-digit string
        cell = self.threeDigits(cell)

        RAMRect = pygame.Rect((x, y), (45, 26)) # Rectangle used to cover the previously displayed value.
        pygame.draw.rect(self.surface, (255, 255, 255), RAMRect)  # Cover the previously displayed value.

        textSurface = self.RAMFont.render(cell, True, (0, 0, 0))  
        self.surface.blit(textSurface, (x + 2, y + 1))  # Render the value in RAM.

        display.update()  # Update the display

    def loadRAM(self, RAM):
        '''
        Load the entire RAM into the graphical surface.
        '''
        address = 0  # Initialize address to 0
        for cell in RAM:  # Loop through the RAM cells
            self.loadRAMCell(cell, address)  # Load each individual RAM cell
            address += 1  # Move to the next address

    def loadRegister(self, value, name):
        '''
        Load and display the value of a single register.
        '''
        x, y = 467, 429 + (60 * self.registers.index(name))  # Calculate the position for the register

        # Convert the register value to a 3-digit string
        value = self.threeDigits(value)

        # Create a rectangle for the register display
        registerRect = pygame.Rect((x, y), (103, 45))  
        pygame.draw.rect(self.surface, (255, 255, 255), registerRect)  # Draw the register background

        textSurface = self.registerFont.render(value, True, (0, 0, 0))  
        self.surface.blit(textSurface, (x + 12, y))  # Render the register value.

        display.update()  # Update the display

    def loadRegisters(self, registers):
        '''
        Load and display all the register values.
        '''
        # Loop through the registers and their corresponding values
        for value, name in zip(registers, self.registers):
            self.loadRegister(value, name)  # Load each individual register

    def setCursorRect(self, lineNum, linePos, offset):
        '''
        Set the position of the cursor based on the current line and position.
        '''
        # Calculate the x and y positions for the cursor based on the line and position
        cursorX = self.distanceFromLeft + 10 * (linePos - offset[0])
        cursorY = self.distanceFromTop + 16 * (lineNum - offset[1])

        # Create the cursor rectangle at the calculated position
        self.cursorRect = pygame.Rect((cursorX, cursorY), (1, 16))  

    def blinkCursor(self, tick):
        '''
        Control the blinking of the cursor every 120 ticks.
        '''
        if tick % 120 < 50:  # If the tick is within the first half of the blink cycle
            self.hideCursor()  # Hide the cursor
        else:
            self.displayCursor()  # Show the cursor

    def displayCursor(self):
        '''
        Display the cursor by drawing a black rectangle.
        '''
        pygame.draw.rect(self.surface, (0, 0, 0), self.cursorRect)  # Draw the cursor as a black rectangle
        display.update()  # Update the display

    def hideCursor(self):
        '''
        Hide the cursor by drawing a white rectangle over it.
        '''
        pygame.draw.rect(self.surface, (255, 255, 255), self.cursorRect)  # Draw a white rectangle to hide the cursor
        display.update()  # Update the display

    def renderLine(self, lineNum, line, rectColour=(255, 255, 255)):
        '''
        Render a single line of code in the text editor.
        '''
        # Calculate the x and y positions for the line based on the line number
        x = self.distanceFromLeft
        y = self.distanceFromTop + 16 * lineNum
        
        lineRect = pygame.Rect((x, y+2), (315, 16)) # Create a rectangle for the line
        textSurface = self.textEditorFont.render(line, True, (0, 0, 0))  # Create the pygame text surface of the line.

        # Draw the background of the line with the specified rectangle color
        pygame.draw.rect(self.surface, rectColour, lineRect)  
        # Rendered text onto the surface
        self.surface.blit(textSurface, (x, y))  

    def renderText(self, code, offset):
        '''
        Render every line of visible code.
        '''
        textEditorRect = pygame.Rect((self.distanceFromLeft, self.distanceFromTop), (315, 625))  
        pygame.draw.rect(self.surface, (255, 255, 255), textEditorRect)  # Draw the text editor background

        lineCount = 0  # Initialize line count
        renderedCode = code[offset[1]:offset[1] + 39]  # Get the section of code to display

        for line in renderedCode:  # Loop through each line of code
            renderedLine = line[offset[0]: offset[0] + 31]  # Slice the line based on the current offset
            renderedLine = ''.join(renderedLine)  # Convert the list of characters into a string
            self.renderLine(lineCount, renderedLine)  # Render the line
            lineCount += 1  # Next line 
            
        display.update()

    def displayInputPrompt(self):
        '''
        Display the input prompt for user input.
        '''
        pygame.draw.rect(self.surface, (0, 0, 255), self.inputPromptRect, 3, 3)  # Draw the blue input prompt
        display.update()  # Update the display

    def hideInputPrompt(self):
        '''
        Hide the input prompt when not needed.
        '''
        pygame.draw.rect(self.surface, (255, 255, 255), self.inputPromptRect, 3, 3)  # Draw a white rectangle to hide the prompt
        display.update()  # Update the display

    def hideUserInput(self):
        '''
        Hide the user input text box.
        '''
        pygame.draw.rect(self.surface, (255, 255, 255), self.inputRect)  # Draw a white rectangle to hide the input box
        display.update()  # Update the display

    def displayUserInput(self, userInput):
        '''
        Display the user input in the input area.
        '''
        self.hideUserInput()  # Hide the input box before displaying the new input
        textSurface = self.ioFont.render(userInput, True, (0, 0, 0))  # Render the user input text
        self.surface.blit(textSurface, (self.inputRectX, self.inputRectY))  # Blit the text
        display.update()  # Update the display

    def hideOutput(self):
        '''
        Hide the current output.
        '''
        pygame.draw.rect(self.surface, (255, 255, 255), self.outputRect)  # Draw a white rectangle to hide the output
        display.update()  # Update the display

    def displayOutput(self, value):
        '''
        Display the output value in the output box.
        '''
        value = str(value) 
        self.hideOutput()  # Hide the output area before displaying the new output
        textSurface = self.ioFont.render(value, True, (0, 0, 0))  # Render the output value
        self.surface.blit(textSurface, (self.outputX, self.outputY))  # Blit the output value text
        display.update()  # Update the display

    def highlightLine(self, lineNum):
        '''
        Highlight a specific line of code in the text editor.
        '''
        # Determine the offset if the line number exceeds 38 for scrolling
        if lineNum > 38:
            offset = (0, lineNum - 38)
        else:
            offset = (0, 0)

        if lineNum < len(self.code):  # Ensure the line number is within the code range
            self.renderText(self.code, offset)  # Render the code text
            self.renderLine(lineNum - offset[1], ''.join(self.code[lineNum]), (200, 50, 50))  # Highlight the current line
            display.update()  # Update the display