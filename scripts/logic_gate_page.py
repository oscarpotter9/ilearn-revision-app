
# Third-Party Libraries
import pygame, random, numpy as np
from pygame import image
from PIL import Image

# Custom Made Modules
from scripts.button import Button # Class used to carry out button animations and actions.
from scripts.logic_gate_checker import LogicGateChecker # Class used check if the users drawing is correct using pretrained neural network
from scripts.logic_gate_page_gui import LogicGatePageGUI # Class used to handle graphical elements of the Logic Gate Page

class LogicGatePage:
    '''
    LogicGatePage Class
        - Manages user events using the game loop.
        - Responds to user events using LogicGatePageGUI object.
    '''
    def __init__(self, surface):
 
        # Dictionary that stores Button objects.
        # Iterated through by 'manageEvents' to determine which button has been pressed and then calls out the corresponding method.
        # Button objects responsible for button animations.
        self.buttons = {
            'exit_button':    Button(self.exitApp, 1197, 15, 1197, 15, 1259, 82, image.load(r'images\unpressed_buttons\exit.png'), image.load(r'images\pressed_buttons\exit.png')),
            'back_button':    Button(self.back, 1126, 15, 1126, 15, 1188, 82, image.load(r'images\unpressed_buttons\back.png'), image.load(r'images\pressed_buttons\back.png')),
            'redo':           Button(self.redo, 190, 561, 190, 561, 315, 683, image.load(r'images\unpressed_buttons\redo.png'), image.load(r'images\pressed_buttons\redo.png')),
            'check':          Button(self.check, 945, 561, 945, 561, 1069, 683, image.load(r'images\unpressed_buttons\check.png'), image.load(r'images\pressed_buttons\check.png'))
            }
        
        self.GUI = LogicGatePageGUI(self.buttons, surface) # Makes changes to the display.
        self.currentLogicGate = None # No logic gate prompt has been generated yet.
        
        self.logicGateChecker = LogicGateChecker() # Instantiate Logic Gate checker.
        
    def randomGate(self):
        '''
        Continuously chooses one of the three random logic gates until it is different from the previous.
        Returns the chosen logic gate.
        '''
        valid = True 

        while valid:
            gate = random.choice(['And', 'Or', 'Not']) # Choose random logic gate.
            if gate != self.currentLogicGate: # If the logic gate is different from the previous.
                valid = False # Break from loop.
            
        self.GUI.displayPrompt(gate) # Display the new prompt
        return gate 

    def exitApp(self):
        '''
        This method is called when the exit button is left-clicked.
        It sets currentPage to None, which causes the program to break from the Logic Gates Page loop,
        and the main game loop, causing the program to terminate.
        '''
        self.currentPage = None
        
    def back(self):
        '''
        This method is called when the back button is left-clicked.
        It sets currentPage to 'main menu page', which causes the program to break from the Logic Gates Page loop,
        and returns currentPage to the main game loop, which causes the program to open the Main Menu Page.
        '''
        self.currentPage = 'main menu page'

    def check(self):
        '''
        This method is called when the user left-clicks the 'check' button.
        This method is responsible for telling the user if their drawing is correct by: 
            1.  Compress and convert image into 1D binary array of size 4000.
            2.  Feed forward through the neural network.
            3.  Display tick or cross to the user depending on the neural networks output.
        '''
        self.GUI.saveUserDrawing() # Saves the users drawing to the working directory
        img = Image.open(r"images\temp\user_logic_gate.png") # Saves the drawing as a PIL object
        resized = img.resize((80, 50)) # 80 by 50px image
        pixels = np.array(resized).flatten() # Convert into RGB pixels array

        # Convert each pixel to black or white
        binaryPixels = np.zeros(4000) # 4000 zeros represents all white pixels 
        for i in range(0, len(pixels), 3): # Step 3 as RGB is 3 digits
            if pixels[i] < 128: # If the pixel is black
                binaryPixels[i//3] = 1 # Set the corresponding index to 1

        # True if user's drawing is correct. Otherwise, False.
        correct = self.logicGateChecker.check(binaryPixels, self.currentLogicGate) 
        
        self.GUI.mark(correct) # Display tick or cross.
        
        if correct: # If the user is correct.
            self.currentLogicGate = self.randomGate() # Display new prompt.

    def redo(self):
        '''
        This method is called when the user left-clicks the 'redo' button.
        This method clears the draw box through the LogicGatePageGUI object.
        '''
        self.GUI.redo()

    def manageEvent(self, event):
        '''
        This method is responsible for responding to user events.
        The 'event' object contains information about the nature of the event.
        The 'x' and 'y' variables are integers that describe the position of the users mouse cursor on the window.
        '''
        if event.type == pygame.MOUSEBUTTONDOWN: # If the user has pressed a mouse button.
            if event.button == 1: # If the left mouse button.
                x, y = pygame.mouse.get_pos() # x and y coordinates of mouse pointer.
                
                if self.GUI.inDrawBox(x, y): # If the mouse pointer is in the draw box.
                    self.GUI.draw() 
                    
                for button in self.buttons.values(): # Loop through each button.
                    if button.isClicked(x, y): # If the user has left-clicked the button.
                        if button.hold(self.GUI.surface): # If the user's mouse pointer is still over the button after mouse button release.
                            button.method() # Carry out the corresponding method.
                        break
      
    def setup(self):
        self.GUI.loadBackground()
        self.GUI.loadButtons()
        self.currentLogicGate = self.randomGate() # Generate random logic gate prompt.

    def run(self, currentPage):
        '''
        This method is responsible for carrying out the game loop, which processes each user event.
        The game loop is only broken out of when the user left-clicks a button that changes the value of the 'currentPage' attribute.
        Otherwise, the program continues to wait for user events.
        '''

        self.setup()
        self.currentPage = currentPage # Used to determine whether to stay in the game loop.

        while self.currentPage == 'logic gate page': # Wait for events until the 'currentPage' changes.
            for event in pygame.event.get(): # Loop through each event in the events queue.
                self.manageEvent(event) # Respond to the event.

        return self.currentPage # Returns the new current page, allowing the main function to determine which page to open next
