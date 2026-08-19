
import pygame # pygame module used for graphics and event handling
from pygame import image

# Import custom modules
from scripts.button import Button # Class used to display buttons, carry out button animations and call button methods
from scripts.lmc_gui import LMCGUI # Class used for handling the Graphical User Interface of the Little Man Computer
from scripts.simulation import Simulation # Class used for pipeling the operations of the Fetch-Decode-Execute cycle simulation
from scripts.text_editor import TextEditor # Class used for handling text editor related events
from scripts.assembler import Assembler # Class used to translate user written mnemonic code into Little Man Computer Instruction Set numeric code

class LMCPage:
    '''
    LMCPage Class
        - Uses a game loop to process user events one by one
        - Uses button objects to respond to user events
        - Uses the 'textEditor' object to handle text editor related events
        - Uses the 'simulation' object to pipeline FDE cycle operations
    '''
    def __init__(self, surface):
   
        '''
        'allButtons' Dictionary
            - Stores each button object that needs to be used by the LMC Page.
            - Not every button is accessible or displayed.
            - Coordinates provided are used to determine button hit boxes and image rendering coordinates.
            - Image objects provided are used to display buttons and carry out button animations.
            - Button(method, blitX, blitY, left, top, right, bottom, unpressedImage, pressedImage, hitBoxType='rect')
        '''
        self.allButtons = {
            'exit_button': Button(self.exitApp, 1197, 15, 1197, 15, 1259, 82, image.load(r'images\unpressed_buttons\exit.png'), image.load(r'images\pressed_buttons\exit.png')),
            'back_button': Button(self.back, 1126, 15, 1126, 15, 1188, 82, image.load(r'images\unpressed_buttons\back.png'), image.load(r'images\pressed_buttons\back.png')),
            'execute': Button(self.execute, 173, 677, 173, 677, 325, 774, image.load(r'images\unpressed_buttons\execute.png'), image.load(r'images\pressed_buttons\execute.png')),
            'halt': Button(self.halt, 173, 677, 173, 677, 325, 774, image.load(r'images\unpressed_buttons\halt.png'), image.load(r'images\pressed_buttons\halt.png')),
            'assemble': Button(self.assemble, 16, 727, 16, 727, 167, 774, image.load(r'images\unpressed_buttons\assemble.png'), image.load(r'images\pressed_buttons\assemble.png')),
            'slow': Button(self.slow, 16, 677, 16, 677, 87, 724, image.load(r'images\unpressed_buttons\slow.png'), image.load(r'images\pressed_buttons\slow.png')),
            'speed': Button(self.speed, 94, 677, 94, 677, 167, 724, image.load(r'images\unpressed_buttons\speed.png'), image.load(r'images\pressed_buttons\speed.png'))
        }
        
        # Stores the button objects that are currently accessible by the user.
        self.currentButtons = {
            'exit_button': self.allButtons['exit_button'],
            'back_button': self.allButtons['back_button'],
            'execute': self.allButtons['execute'],
            'assemble': self.allButtons['assemble'],
            'slow': self.allButtons['slow'],
            'speed': self.allButtons['speed']
            }
        '''
        (left, top, right, bottom)
        Coordinates of the boundaries of the text editing box
        Used to detemine if the user has left clicked the box.
        '''
        self.textEditorHitBox = (7, 7, 335, 652)
        
        '''
        Custom object used to display visual changes in the window such as:
            - text rendering
            - memory cell changing
            - loading background
            - loading buttons
        ''' 
        self.GUI = LMCGUI(self.currentButtons, surface)

        self.state = 'default' # Used to determine which actions the user is allowed to carry out and whether the simulation is occuring.
        self.code = [[]] # 2D array, stores users code, initial value is 1 empty line.
        self.RAM = [0 for i in range(100)] # 1D array, stores the contents of RAM, initial value is 100 zeros.
        self.registers = [0 for i in range(5)] # 1D array, stores the values of each register, inital value is 5 zeros.
        
        '''
        Custom object used to manage the text editor such as:
            - position of text cursor
            - contents of text editor
            - text editor offset
            - responding to text editor user events
        '''
        self.textEditor = TextEditor(self.GUI, self.code) 

        self.FPS = 120 # Used to determine the rate at which each frame is carried out.
        self.tick = 0 # A counter used to carry operations out after specific time intervals. Initial value 0.
        self.simSpeed = 64 # Determines the number of frames to be carried out before the next operation is carried out in the simulation.
        self.clock = pygame.time.Clock() # Pygame clock object used to syncronise the game loop. Ensures each iteration is carried out after uniform time intervals.
     
    def slow(self):
        '''
        This method is called when the user left-clicks the 'slow' button.
        This method decreases the speed of the simulation by doubling the number of frames to be executed before the next operation is carried out.
        The maximum number of frames to wait is 512. Approximately 4.27 seconds.
        '''
        if self.simSpeed < 512: # Cannot exceed 512 frame wait time.
            self.simSpeed *= 2 # Wait time is doubled.
        
    def speed(self):
        '''
        This method is called when the user left-clicks the 'speed' button.
        This method decreases the speed of the simulation by halving the number of frames to be executed before the next operation is carried out.
        The minimum number of frames to wait is 1. Approximately 8.3 milliseconds.
        '''
        if self.simSpeed > 1:
            self.simSpeed /= 2

    def textEditorClicked(self, x, y):
        '''
        This method returns True if the x and y coordinates provided lie within the boundaries of the text editor.
        This method reurns False if the x and y coordinates provided lie outside the boundaries of the text editor.
        '''
        left, top, right, bottom = self.textEditorHitBox
        return (left < x < right and top < y < bottom)

    def execute(self):
        '''
        This method is called when the 'execute' button is left-clicked. 
        This method is responsible for initialising the simulation and preparing the program to carry it out.
        '''
        self.currentButtons.pop('execute') # The 'execute' button can no longer be pressed as it is replaced by the 'halt' button.
        self.currentButtons['halt'] = self.allButtons['halt'] # The 'halt' can now be pressed by the user.
        self.GUI.loadButtons()
        
        self.state = 'simulating' # The programs state changes to 'simulating'. This enables the 'manageSimulation' method to be called every frame.
        self.GUI.hideCursor() # The text cursor is not visible to indicate that the text editor is no longer accessible.

        self.simulation = Simulation(self.RAM, self.GUI) # The simulation object is initialised with the contents of RAM.
        self.currentOperation = self.simulation.setMarToPc # The next method to be called for the simulation is 'setMarToPc' as that is the first stage of the FDE cycle.
        self.tick = 0 # Reset 'tick' so that the first operation can be carried out immediately.
        
    def halt(self):
        '''
        This method is called when the 'halt' button is left-clicked.
        This method is responsible for changing the state of the program back to the default state.
        '''
        self.currentButtons.pop('halt') # The 'halt' button can no longer be pressed as it is replaced by the 'execute' button.
        self.currentButtons['execute'] = self.allButtons['execute'] # The 'execute' button can now be pressed by the user.
        self.GUI.loadButtons() # Reload the buttons so that the 'halt' button is no longer being displayed.
        self.GUI.hideInputPrompt() # Hide the input prompt for the instance that the user was currently being asked for an input.
        self.GUI.renderText(self.code, (0, 0)) # Rerender the text to remove the red tracking bar.
        self.state = 'default' # Prevents 'manageSimulation' from being called.

    def assemble(self):
        '''
        This method is called when the user left-clicks the assemble button.
        This method uses the assembler class to translate the user's code into numeric Little Man Computer code,
        and display it in RAM.
        '''
        self.code = self.textEditor.removeEmptyLines() # Remove the empty lines.
        self.GUI.renderText(self.code, (0, 0)) # Render the text with no empty lines.
        self.GUI.setCode(self.code) # Allows the GUI to render highlighted lines for program tracking.
        self.RAM = Assembler(self.code).assemble() # Convert user code to numeric code.
        self.GUI.loadRAM(self.RAM) # Display RAM values in graphicl RAM.

    def exitApp(self):
        '''
        This method is called when the exit button is left-clicked.
        It sets currentPage to None, which causes the program to break from the LMC Page loop,
        and the main game loop, causing the program to terminate.
        '''
        self.currentPage = None
    
    def back(self):
        '''
        This method is called when the back button is left-clicked.
        It sets currentPage to 'main menu page', which causes the program to break from the LMC Page loop,
        and returns currentPage to the main game loop, which causes the program to open the Main Menu Page.
        '''
        self.currentPage = 'main menu page'

    def manageEvent(self, event, x, y):
        '''
        This method is responsible for responding to user events.
        The 'event' object contains information about the nature of the event.
        The 'x' and 'y' variables are integers that describe the position of the users mouse cursor on the window.
        '''
        if event.type == pygame.MOUSEBUTTONDOWN: # If the user has pressed a mouse button
            if event.button == 1: # If the mouse button is the left mouse button
                for button in self.currentButtons.values(): # Checks each button to determine if it has been left clicked
                    
                    # True if x and y coordinates lie within the button. 
                    # False if x and y coordinates lie outside of the button.
                    if button.isClicked(x, y): 
                        
                        # Carry out button animation and,
                        # Return True if the user's arrow cursor is still on the button
                        if button.hold(self.GUI.surface):
                            button.method() # Carry out corresponding button action
                            break  
                        
                if self.state != 'simulating' and self.state != 'inputting': # cannot use the text editor if the program is currently simulating
                    if self.textEditorClicked(x, y): # If the user's arrow cursor is within the text editing box.
                        self.state = 'text editing' # Allows the program to call the 'textEditor.manageEvents' method.
                    elif self.state != 'default': # If the user has left-clicked outside the text editor box.
                        self.state = 'default' # Prevents the 'textEditor.manageEvents' method from being called.
                        self.GUI.hideCursor() # Indicates that the text editor is no longer open.
                    
        elif event.type == pygame.MOUSEMOTION: # If the user has moved their arrow cursor.
            if self.textEditorClicked(x, y): # If the arrow cursor is currently over the text editing box.
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_IBEAM) # Set the cursor to the IBEAM cursor.
            else: # If the arrow cursor is currently away from the text cursor.
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW) # Set the cursor to the ARROW cursor.

        if self.state == 'text editing': # If the text editor is open.
            self.textEditor.manageEvent(event, x, y) # Manage the text editor events.
            
        elif self.state == 'inputting': # If the user is inputting for the simulation.
            self.currentOperation = self.currentOperation(event) # Manage the inputting events and set the next operation.
            
            if self.currentOperation != self.simulation.getUserInput: # If the user has finished inputting.
                self.tick = 0 # Reset the counter so that the next operation is carried out immediately.
                self.state = 'simulating' # Allows the next operation to be carried out.
       
    def manageSimulation(self):
        '''
        This method is called after every frame when the program is in the simulating state.
        This method determines whether the next operation of the simulation should be carried out,
        and then it calls the corresponding method.
        '''
        if self.tick % self.simSpeed == 0: # Only carry out the next operation after 'simSpeed' number of frames have been called.
            if self.currentOperation == 'halt': # If the HLT function is being executed.
                self.halt() # End the simulation.
            elif self.currentOperation == self.simulation.getUserInput: # If the INP function is being executed.
                self.state = 'inputting' # Allows the program to respond to user input.
            else: # If any other operation is to be carried out.
                self.currentOperation = self.currentOperation() # Call the corresponding method and set the next method to be called.

    def setup(self):
        
        self.GUI.loadBackground()
        self.GUI.loadButtons()
        self.GUI.loadRAM(self.RAM) # Display the contents of RAM in the graphical representation of RAM.
        self.GUI.loadRegisters(self.registers) # Display the contents of the registers in the graphical representation of the CPU.
        self.GUI.renderText(self.code, (0,0))

    def run(self, currentPage):
        '''
        This method is responsible for carrying out the game loop, which processes each user event.
        The game loop is only broken out of when the user left-clicks a button that changes the value of the 'currentPage' attribute.
        Otherwise, the program continues to wait for user events.
        '''
        
        self.currentPage = currentPage
        self.setup()

        while self.currentPage == 'lmc page': # Break out of game loop when currentPage changes from 'lmc page'
            self.clock.tick(self.FPS) # Each iteration is executed in regular intervals.
            self.tick = (self.tick+1) % 512 # Increment the tick value and reset it if it is equal to 512.
            
            for event in pygame.event.get(): # Iterates through event queue, one event at a time
                x, y = pygame.mouse.get_pos() # 'x' and 'y' are coordinates of the arrow cursor
                self.manageEvent(event, x, y) # Respond to user event
                
            if self.state == 'simulating': # If the simulation is occuring.
                self.manageSimulation() # Carries out the next operation of the simulation if necessary.

            elif self.state == 'text editing': # If the user is in the text editor.
                self.GUI.blinkCursor(self.tick) # Blink the cursor if necessary.
                
        return self.currentPage # Returns the new current page, allowing the main function to determine which page to open next
