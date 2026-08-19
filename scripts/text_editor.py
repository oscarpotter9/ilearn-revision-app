
import pygame, keyboard, pyperclip, time

class TextEditor:
    '''
    TextEditor Class
        - Responds to user's text editor events:
            - character keys
            - backspace key
            - return key
            - mouse click
            - arrow keys
            - pasting from clipboard
        - Keeps track of the position of the text cursor.
        - Keeps track of the display's offset value for text rendering.
    '''
    def __init__(self, GUI, code):
        self.GUI = GUI # LMCGUI object.
        self.code = code # User written program code. 2D arrary.
        
        self.distanceFromTop, self.distanceFromLeft = (15, 15) # Top-left coordinatesof text editor.
        self.maxTypeDelay = 256 # Starting delay between two 'keyMethods' in the 'holdKey' method in milliseconds.
        self.minTypeDelay = 16 # Fastest delay between two 'keyMethods' in the 'holdKey' method in milliseconds.
        self.width = 31 # Number of characters that can be displayed horizontally
        self.height = 39 # Number of characters that can be displayed vertically
        
        self.linePos, self.lineNum = 0, 0 # Initial text cursor position.
        
        '''
        'offset' is represented by 2 integers to inform the LMCGUI object on what text it should render.
        This allows the user the write text beyond the visible boundary of the text editor and for it to continue to be rendered.
        When the user types over the edge of the text editor, the corresponding index of 'offset' is incremented or changed.
        '''
        self.offset = [0, 0]
        
    def setCursorPosition(self, x, y):
        '''
        Convert the x and y coordinates of the user's mouse pointer into a position in the text editor.
        Set the text cursor position (lineNum, linePos) to the calculated values.
        This method is called when the user left-clicks the text editing box.
        '''
        
        # Calculate the raw position of the text cursor. 
        lineNum = (y - self.distanceFromTop)//16 + self.offset[1]
        linePos = (x - self.distanceFromLeft + 5)//10 + self.offset[0]
        
        numberOfLines = len(self.code) 
        
        # The user cannot access lines that do not exist.
        if lineNum > numberOfLines - 1:
            lineNum = numberOfLines - 1
        elif lineNum < 0:
            lineNum = 0
            
        lineLength = len(self.code[lineNum])

        # The user cannot access a position in the line that does not exist.
        if linePos > lineLength: 
            linePos = lineLength
            
        self.linePos, self.lineNum = linePos, lineNum # Set the attributes.
     
    def getLineLength(self):
        return len(self.code[self.lineNum])

    def removeEmptyLines(self):
        '''
        This method is called when the user left-clicks the 'assemble' button.
        This method is called to remove any empty lines from the user's code.
        This is required so the Program Counter directly maps on to the line number of the user's code.
        This ensures that the code tracking bar is displayed on the correct line of code.
        '''
        newCode = [] # User's code without any empty lines.
        for line in self.code: # Check each line one by one.
            empty = True 
            
            for c in line: # For each character in the line.
                if c != ' ': # If a single character is not a space.
                    empty = False # The line must not be empty.
                    break # Break from loop to improve efficiency.

            if not empty: # If the line is not empty.
                newCode.append(line) # Add the line to 'newCode'

        if newCode == []: # If there is no lineleft. 
            newCode.append([]) # Add a single empty line to the code.
                
        self.code = newCode.copy()
        return newCode.copy() # Return the new code.

    def leftArrow(self):
        '''
        Called when the user presses the left arrow key.
        '''
        if self.linePos != 0: # If cursor is not at the start of a line.
            self.linePos -= 1 # Move text cursor one position to the left.
        else:
            if self.lineNum != 0: # If cursor is not on the first line.
                # Moce text cursor to the end of the line above.
                self.lineNum -= 1 
                self.linePos = self.getLineLength()
            
    def rightArrow(self):
        '''
        Called when the user presses the right arrow key.
        '''
        if self.linePos < self.getLineLength(): # If cursor is not at the end of a line.
            self.linePos += 1 # Move text cursor one position to the right.
        else:
            if self.lineNum < len(self.code)-1: # If text cursor is not on the last line.
                # Move text cursor to the start of the line below it.
                self.lineNum += 1 
                self.linePos = 0
            
    def upArrow(self):
        '''
        Called when the user presses the up arrow key.
        '''
        if self.lineNum != 0: # If the cursor is not on the first line.
            self.lineNum -= 1 # Move the text cursor up one line.
            if self.linePos > self.getLineLength(): # If the text cursor is beyond the end of the line.
                self.linePos = self.getLineLength() # Move the text cursor to the end of that line.
        
    def downArrow(self):
        '''
        Called when the user presses the down arrow.
        '''
        if self.lineNum < len(self.code) - 1: # If the cursor is not on the last line.
            self.lineNum +=1 # Moce the text cursor down one line.
            if self.linePos > self.getLineLength(): # If the text cursor is beyond the end of the line.
                self.linePos = self.getLineLength() # Move th text cursor ro rhe end of that line.


    def typeCharacter(self, key):   
        '''
        Called when the user presses a character key.
        Inserts the key into the correct position of the text editor.
        '''
        if key.isalpha(): # If a letter character key is pressed.

            # Determine if the character should be uppercase by seeing if capslock is on and if the shift key is being held.
            capslock = False if pygame.key.get_mods() & pygame.KMOD_CAPS == 0 else True
            shift = keyboard.is_pressed("shift")
            
            if shift != capslock: # If exactly one is True.
                key = chr(ord(key) - 32) # Convert key to capital letter.
                
        self.code[self.lineNum].insert(self.linePos, key) # Insert the key in the position of the text cursor.
        self.linePos += 1 # Incremenet the text cursor.
            
    def enter(self):
        '''
        Called when the user presses the enter key.
        Inserts a new line and carries text over if necessary.
        '''
        carriedOver = self.code[self.lineNum][self.linePos:] # Text to be carried to the next line is the text that comes after the cursor.
        self.code[self.lineNum] = self.code[self.lineNum][:self.linePos] # Remove the carried over text.
        self.code.insert(self.lineNum + 1, carriedOver) # Insert the new line.
        self.lineNum += 1 # Move cursor to the next line.
        self.linePos = 0 # Move cursor to the start of the line.
        
    def backspace(self):
        '''
        Called when the user presses the backspave key.
        Deletes a character if the cursor comes after a character.
        Deletes a line if the cursor is at the start of a line.
        '''
        if self.linePos != 0: # If the cursor is not at the start of a line.
            self.linePos -= 1 # Move the text cursor one space to the left.
            self.code[self.lineNum].pop(self.linePos) # Remove the character that had come before the cursor.
            
        elif self.lineNum != 0: # If the cursor is at the start of a line.
            carryOver = self.code.pop(self.lineNum) # Remove and store the line from the code.
            self.lineNum -= 1 # Move the cursor up one line.
            self.linePos = len(self.code[self.lineNum]) # Move the cursor to the end of the line.
            self.code[self.lineNum] += carryOver # Add the text from the deleted line to the end of the current line.
        
        # Automatic horizontal scrolling the text editor.
        if self.linePos < self.offset[0] + 12 and self.offset[0] != 0: 
            self.offset[0] -= 1  
  
    def paste(self):
        '''
        Called when the user pressed "ctrl+v".
        Inserts text from the clipboard into the text editor.
        '''
        clipboard = pyperclip.paste() # Get text from clipboard, stored as a string.
        clipboard = clipboard.split('\r\n') # Split into array of lines.
        
        carryOver = self.code[self.lineNum][self.linePos:] # Temporarily store the text that comes after the text cursor.
        self.code[self.lineNum] = self.code[self.lineNum][:self.linePos] # Remove the text that comes after the text cursor.
        self.code[self.lineNum] += list(clipboard[0]) # Add the first line of the clipboard to the current line.
        
        for line in clipboard[1:]: # Loop through the rest of the lines in the clipboard.
            
            # Insert the next line of the clipboard into the code.
            self.lineNum += 1 
            self.code.insert(self.lineNum, list(line))
            
        self.linePos = len(self.code[self.lineNum]) # Move text cursor to the end of the line.
        self.code[self.lineNum] += carryOver # Add the carried over text to the end of the line.
        
    def holdKey(self, keyMethod):
        '''
        This method continuously carries out the key method until the user lets go of the key.
        '''
        keyMethod() # Initial key method to carry out.
        self.update() # Update display
        hold = True
        delay = self.maxTypeDelay # Time between each keyMethod measured in milliseconds.
        
        while hold:
            timestamp = time.time()
            wait = 0 # How long since the previous keyMethod has been called
            while wait < delay and hold: # Keep waiting until it is time to call the next key method or the user has released the key.
                for event in pygame.event.get(): # Check each event in the game loop, one at a time.
                    if event.type == pygame.KEYUP: # If the user has let go of the key.
                        hold = False
                        
                wait = (time.time() - timestamp) * 1000 # Update time since the previous 'keyMethod' call.
                
                if wait > delay: # After the wait time has expired.
                    keyMethod() # Carry out the key's action again.
                    self.update() # Update the display.
                    delay = self.decreaseDelay(delay) # Decrease the wait time to carry out the next 'keyMethod'
                    
    def decreaseDelay(self, delay):
        '''
        Called by the 'holdKey' method to reduce the delay between two 'keyMethod' calls.
        '''
        if delay > self.minTypeDelay: # delay cannot exceed the minimum delay
            delay = delay/2 # delay time is halved
        return delay
    
    def calculateOffset(self):
        '''
        This method is used to change the offset of the text editor's display.
        This allows the program to automatically scroll vertically and horizontally when the user types over the edge of the text box.
        The value that is calculated is used by the LMCGUI object to render the correct segement of the text.
        offset[0] --> horizontal offset
        offset[1] --> vertical offset
        '''
        if self.linePos > self.offset[0] + self.width: # If the text cursor goes over the right edge.
            self.offset[0] = self.linePos - self.width # Set 'offset' to the index of the first displayed character.
        elif self.linePos < self.offset[0]: # If the text cursor goes over the left edge.
            self.offset[0] = self.linePos # Set 'offset' to the index of the first displayed character.
            
        if self.lineNum > self.offset[1] + self.height - 1: # If the text cursor goes over the bottom edge.
            self.offset[1] = self.lineNum - (self.height - 1) # Set 'offset' to the index of the first displayed character.
        elif self.lineNum < self.offset[1]: # If the text cursor goes over the top edge.
            self.offset[1] = self.lineNum # Set 'offset' to the index of the first displayed character.
               
    def update(self):
        '''
        Uses the LMCGUI object fully display the changes made to the text editor.
        '''
        self.calculateOffset() # Calculate any changes to the offset.
        self.GUI.renderText(self.code, self.offset) # Render the text
        self.GUI.setCursorRect(self.lineNum, self.linePos, self.offset) # Set the new text cursor's graphical position.
        self.GUI.displayCursor() # Display the text cursor.
            
    def manageEvent(self, event, x, y):
        '''
        This method is directly called from the LMCPage class.
        This is responsible for deciding which actions to be carried out depending on the user's input.
        'event' is an object that stores information about the user's input, such as the key or mouse button pressed.
        'x' and 'y' are integers that represent the coordinates of the user's mouse pointer.
        '''
        if event.type == pygame.MOUSEBUTTONDOWN: # If the user has pressed a mouse button.
            if event.button == 1: # If the user has left-clicked.
                self.setCursorPosition(x, y) # Set the new position of the text cursor.
                self.update() # Update the display of the text editor.

        elif keyboard.is_pressed("ctrl+v"): # If the user has pressed "ctr+v".
            self.paste() # Paste the text from the clipboard into the text editor.
            self.update() # Update the display of the text editor.

        elif event.type == pygame.KEYDOWN: # If the user has pressed a key.
            keyMethod = None 

            if (pygame.K_a <= event.key <= pygame.K_z or 
                event.key == pygame.K_SPACE or 
                pygame.K_0 <= event.key <= pygame.K_9): # If character key is pressed
             
                self.typeCharacter(chr(event.key))
             
            elif event.key == pygame.K_BACKSPACE: # If backspace key pressed
                keyMethod = self.backspace
            elif event.key == pygame.K_RETURN: # If return key pressed
                keyMethod = self.enter
            elif event.key == pygame.K_LEFT: # If left arrow key pressed
                keyMethod = self.leftArrow
            elif event.key == pygame.K_RIGHT: # If right arrow key pressed
                keyMethod = self.rightArrow
            elif event.key == pygame.K_UP: # If up arrow key pressed
                keyMethod = self.upArrow
            elif event.key == pygame.K_DOWN: # If down arrow key pressed
                keyMethod = self.downArrow
            
            if keyMethod is not None:
                # Carry out keyMethod once if the user immediately releases the key. 
                # Otherwise, carry out the keyMethod repeatidly until the user releases it.
                self.holdKey(keyMethod)
            else:
                self.update() # Update the display of the text editor.
