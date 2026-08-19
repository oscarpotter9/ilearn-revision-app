
# Third-party libraries
import pygame
from pygame import image, display

# Custom made module
from scripts.button import Button # Class used to carry out button animations and actions.
from scripts.topic_selector_page_gui import TopicSelectorPageGUI # Class used to handle the graphical elements of the Topic Selector Page

class TopicButton(Button):
    '''
    This class is responsible for displaying the topic buttons onto the screen using pygame shape objects.
    The method called by topic button can be the same. The 'name' attribute is used to differentiate between each button.
    '''
    def __init__(self, method, name, blitX, blitY, left, top, right, bottom, unpressedImage, pressedImage, hitboxType = 'rect'):
        super().__init__(method, blitX, blitY, left, top, right, bottom, unpressedImage, pressedImage, hitboxType)
        self.name = name

    def press(self, surface):
        '''
        This method is used to display the selected topic button.
        '''
        if self.name == 'select_all': # If the button is the select all button.
            textDisplacementX, textDisplacementY = 40, 10 # Button text is displayed 40 pixels from the left and 10 pixels from the top.
        else: # If the button is a topic button.
            textDisplacementX, textDisplacementY = 20, 22 # Button text is displayed 20 pixels from the left and 22 pixels from the top.

        pygame.draw.circle(self.pressedImage[0][0], self.pressedImage[0][1], self.pressedImage[0][2], self.pressedImage[0][3]) # Left round edge of the button.
        pygame.draw.circle(self.pressedImage[1][0], self.pressedImage[1][1], self.pressedImage[1][2], self.pressedImage[1][3]) # Right round edge of the button.
        pygame.draw.rect(self.pressedImage[2][0], self.pressedImage[2][1], self.pressedImage[2][2]) # Rectangle that connects the two round egdes.
        surface.blit(self.pressedImage[3], (self.blitX + textDisplacementX, self.blitY + textDisplacementY)) # Text of the button.
        display.update()
                           
    def unpress(self, surface):
        '''
        This method is used to display the unselected topic button.
        '''
        if self.name == 'select_all': # If the button is the select all button.
            textDisplacementX, textDisplacementY = 40, 10 # Button text is displayed 40 pixels from the left and 10 pixels from the top.
        else: # If the button is a topic button.
            textDisplacementX, textDisplacementY = 20, 22 # Button text is displayed 20 pixels from the left and 22 pixels from the top.
            
        pygame.draw.circle(self.unpressedImage[0][0], self.unpressedImage[0][1], self.unpressedImage[0][2], self.unpressedImage[0][3]) # Left round edge of the button.
        pygame.draw.circle(self.unpressedImage[1][0], self.unpressedImage[1][1], self.unpressedImage[1][2], self.unpressedImage[1][3]) # Right round edge of the button.
        pygame.draw.rect(self.unpressedImage[2][0], self.unpressedImage[2][1], self.unpressedImage[2][2]) # Rectangle that connects the two round egdes.
        surface.blit(self.pressedImage[3], (self.blitX + textDisplacementX, self.blitY + textDisplacementY)) # Text of the button.
        display.update()        

    def getName(self):
        return self.name
        
class TopicSelectorPage:
    '''
    This class is used to manage the events and responses of the Topic Selector Page.
    It uses the 'run' method to continuously check for user events and then uses the 'manageEvents' method to respond to them.
    '''
    def __init__(self, surface):

        self.previousTopics = []
        self.currentTopics = [] 

        self.buttons = self.getButtons() # The dictionary of buttons used to respond to user events.

        # These are the dictionary of topics.
        # These contain both the text required to display the topic buttons to the screen,
        # and the topic codes to be added to the 'currentTopics' list.
        self.topics = {
            '1.1': {'1.1.1': 'Structure and Function of the Processor', '1.1.2': 'Types of Processor', '1.1.3': 'Input, Output and Storage'},
            '1.2': {'1.2.1': 'Systems Software', '1.2.2': 'Applications Generation', '1.2.3': 'Software Development', '1.2.4': 'Types of Programming Language'},
            '1.3': {'1.3.1': 'Compression, Encryption and Hashing', '1.3.2': 'Databases', '1.3.3': 'Networks', '1.3.4': 'Web Technologies'},
            '1.4': {'1.4.1': 'Data Types', '1.4.2': 'Data Structures', '1.4.3': 'Boolean Algebra'},
            '1.5': {'1.5.1': 'Computing Related Legislation', '1.5.2': 'Moral and Ethical Issues'},
            '2.1': {'2.1.1': 'Thinking Abstractly', '2.1.2': 'Thinking Ahead', '2.1.3': 'Thinking Procedurally', '2.1.4': 'Thinking Logically', '2.1.5': 'Thinking Concurrently'},
            '2.2': {'2.2.1': 'Programming Techniques', '2.2.2': 'Computational Methods'},
            '2.3': {'2.3.1': 'Algorithms'}
            }
        
        self.GUI = TopicSelectorPageGUI(self.buttons, surface) 

        self.unitColours = {'1.1': [(201, 218, 248), (151, 176, 220)], '1.2': [(220, 177, 244), (180, 136, 205)], 
                            '1.3': [(249, 203, 224), (220, 159, 187)], '1.4': [(252, 198, 116), (206, 154, 76)],
                            '1.5': [(255, 255, 151), (203, 203, 98)],  '2.1': [(182, 215, 168), (143, 182, 126)], 
                            '2.2': [(208, 224, 227), (155, 184, 189)], '2.3': [(234, 209, 220), (198, 162, 178)]}
             
        # List of topic buttons that are iterated through to determine whether one has been selected.
        # Used to display the selected or unselected button images on the screen.
        self.topicButtons = []
        
        self.firstTopicCoord = (40, 161) # Coordinates of where the first topic button is to be displayed.
        self.selectAllFromUnitCoord = (808, 505) # Coordinates of the 'select all' button on the unit file.
    
    def getButtons(self):
        '''
        This method is used to declare the 'buttons' dictionary for the topic selector page. This does not include the topic buttons.
        The dictionary is iterated through using the button method 'isClicked' to determine whether or not any button has been pressed.
        '''
        buttons = {'back_button':  Button(self.back, 33, 634, 33, 642, 159, 701, image.load(r'images\unpressed_buttons\ts_back.png'), image.load(r'images\pressed_buttons\ts_back.png')),
            'select_all_button':   Button(self.selectAll, 634, 714, 634, 714, 920, 781, image.load(r'images\unpressed_buttons\select_all.png'), image.load(r'images\pressed_buttons\select_all.png')),
            'deselect_all_button': Button(self.deselectAll, 304, 714, 304, 714, 617, 781, image.load(r'images\unpressed_buttons\deselect_all.png'), image.load(r'images\pressed_buttons\deselect_all.png')),
            'get_cards_button':    Button(self.getCards, 937, 714, 937, 714, 1257, 781, image.load(r'images\unpressed_buttons\get_cards.png'), image.load(r'images\pressed_buttons\get_cards.png')),
            '1.1':                 Button(self.loadUnitFile, 160, 634, 160, 642, 297, 701, image.load(r'images\unpressed_buttons\unit1-1.png'), image.load(r'images\pressed_buttons\unit1-1.png')),
            '1.2': Button(self.loadUnitFile, 298, 634, 298, 642, 436, 701, image.load(r'images\unpressed_buttons\unit1-2.png'), image.load(r'images\pressed_buttons\unit1-2.png')),
            '1.3': Button(self.loadUnitFile, 437, 634, 437, 642, 574, 701, image.load(r'images\unpressed_buttons\unit1-3.png'), image.load(r'images\pressed_buttons\unit1-3.png')),
            '1.4': Button(self.loadUnitFile, 575, 634, 575, 642, 712, 701, image.load(r'images\unpressed_buttons\unit1-4.png'), image.load(r'images\pressed_buttons\unit1-4.png')),
            '1.5': Button(self.loadUnitFile, 713, 634, 713, 642, 850, 701, image.load(r'images\unpressed_buttons\unit1-5.png'), image.load(r'images\pressed_buttons\unit1-5.png')),
            '2.1': Button(self.loadUnitFile, 851, 634, 851, 642, 989, 701, image.load(r'images\unpressed_buttons\unit2-1.png'), image.load(r'images\pressed_buttons\unit2-1.png')),
            '2.2': Button(self.loadUnitFile, 990, 634, 990, 642, 1127, 701, image.load(r'images\unpressed_buttons\unit2-2.png'), image.load(r'images\pressed_buttons\unit2-2.png')),
            '2.3': Button(self.loadUnitFile, 1128, 634, 1128, 642, 1265, 701, image.load(r'images\unpressed_buttons\unit2-3.png'), image.load(r'images\pressed_buttons\unit2-3.png'))
                }
        return buttons

    def deselectAll(self):
        '''
        This method is called when the user left-clicks the 'deselect all' button.
        It is responsible for ensuring that no topic has been selected by the user.
        '''
        self.currentTopics = [] # No topics currently selected.
        self.GUI.displayTopicButtons(self.currentTopics, self.topicButtons) # Redisplay the buttons.

    def selectAll(self):
        '''
        This method is called when the user left-clicks the 'select all' button.
        It makes every topic selected by adding every topic code to 'currentTopics' list.
        '''
        self.currentTopics = [] # Reset the 'currentTopics' list to be added to.
        for unit in self.topics.values(): # Loop through each unit's topics in the dictionary.
            for topic in unit.keys(): # Loop through each topic code of the unit.
                self.currentTopics.append(topic) # Add the topic code to 'currentTopics'
                
        self.GUI.displayTopicButtons(self.currentTopics, self.topicButtons) # Redisplay the topic buttons as selected.

    def getCards(self):
        '''
        This method is called when the user left-clicks the 'get cards' button.
        It sets the current page to 'flash card page', which causes the topic selector game loop to be broken from.
        This allows the currently selected topics to be returned to the flashcard page.
        '''
        self.currentPage = 'flash card page'
        
    def back(self):
        '''
        This method is called when the user left-clicks the 'back' button.
        It sets the current page to 'flash card page;, which causes the topic selector game loop to be broken from.
        Before it is broken from, the currently selected topics is set to the previouslt selected topics.
        This causes the users new topic selections to not be applied.
        '''
        self.currentPage = 'flash card page'
        self.currentTopics = self.previousTopics

    def selectAllFromUnit(self):
        '''
        This method is called when the user left-clicks the 'select all' all button on the unit file.
        This causes the program to select all of the topics that are in the currently opened unit file.
        '''
        for topic in self.topicButtons[:-1]: # Loop through the currently displayed topic buttons (not including the select all button).
            if topic.getName() not in self.currentTopics: # If the topic is not already selected.
                self.currentTopics.append(topic.getName()) # Select the topic.
                
        self.GUI.displayTopicButtons(self.currentTopics, self.topicButtons) # Redisplay the topic buttons of the unit.

    def selectTopicButton(self, topicCode):
        '''
        This method is called when the user left-clicks a topic button.
        If the topic button was already selected, it is unselected.
        If the topic button was unselected, it is selected.
        '''
        if topicCode in self.currentTopics: # If the topic code is selected.
            self.currentTopics.remove(topicCode) # Deselect the topic.
        else: # If the topic code is unselected.
            self.currentTopics.append(topicCode) # Select the topic.
            
        self.GUI.displayTopicButtons(self.currentTopics, self.topicButtons) # Redisplay the topic buttons of the opened file.
        
    def loadUnitFile(self):
        '''
        This method is called when the user left-clicks a unit button. 
        This method is responsible for allowing the corresponding topic buttons to be accessible.
        This is done by adding each topic button object to a list to be iterated through by the 'manageEvents' method.
        '''
        unit = self.currentFile # The unit to be
        self.topicButtons = [] # reset the topic buttons list

        unpressedColour = self.unitColours[unit][0] # Colour of an unselected button.
        pressedColour = self.unitColours[unit][1] # Colour of a selected button.

        x, y = self.firstTopicCoord # coordinates of first topic button
        for topicCode, topicName in zip(self.topics[unit].keys(), self.topics[unit].values()): # Loop through the topics of the current unit file.
            
            # Instantiate Topic Button object
            topicButton = TopicButton(self.selectTopicButton, topicCode, x, y, x, y, x+701, y+69, 
                                      self.GUI.topicButton(unpressedColour, topicCode + ' - ' + topicName, x, y), 
                                      self.GUI.topicButton(pressedColour, topicCode + ' - ' + topicName, x, y))
            
            self.topicButtons.append(topicButton) # Add the topic button to the list of accessible topic buttons.
            y += 80 # Increment the y coordinate for the next button
          
        x,y = self.selectAllFromUnitCoord # Coordinates of the 'select all' button to be displayed.
        # Instantiate the 'select all' button
        selectAllButton = TopicButton(self.selectAllFromUnit, 'select_all', x, y, x, y, x+400, y+69, 
                                      self.GUI.selectAllFromUnit(unpressedColour, 'Select All', x, y), 
                                      self.GUI.selectAllFromUnit(pressedColour, 'Select All', x, y))
        
        self.topicButtons.append(selectAllButton) # Add the select all button to the list of buttons.
        self.GUI.loadFile(self.currentTopics, self.topicButtons, unit) # Load the new file and topic buttons.
                             
    def manageEvents(self, event):
        '''
        This method is called for every time the program detects a user event.
        'event' --> an object that contains information about the users event to determine the appropriate response.
        '''
        if event.type == pygame.MOUSEBUTTONDOWN: # If the user has pressed a mouse button.
            if event.button == 1: # If the user has left-clicked.
                x, y = pygame.mouse.get_pos() # Coordinates of the users mouse pointer.
                for button, key in zip(self.buttons.values(), self.buttons.keys()): # Loop through each non-topic button.
                    if button.isClicked(x, y) and key != self.currentFile: # If the button has been clicked and is not the currently opened unit file
                        if button.hold(self.GUI.surface): #  If the user's mouse pointer is still over the button at the moment of release.
                        
                            if key in self.topics.keys(): # If the button is a unit button.
                                self.currentFile = key # Change the currently opened unit file.

                            button.method() # Call corresponding button method.
                            
                for button in self.topicButtons: # Loop through each topic button.
                    if button.isClicked(x, y): # If the topic button has been left-clicked.
                        
                        if button.name == 'select_all': # If the button is the 'select all' button.
                            if button.hold(self.GUI.getSurface()): # If the user's mouse pointer is still over the button at the point of release.
                                button.method() # Call corresponding button method.
                        else: # If the button is an actual topic button.
                            button.method(button.getName()) # Select the topic.

    def setup(self):
        self.GUI.loadBackground()
        self.GUI.loadButtons()
        # Used to determine which user file to be displayed. When the Topic Selector Page is entered, no file is to be displayed.
        self.currentFile = None
        self.topicButtons = []

    def run(self, currentTopics):
        '''
        This method is the game loop.
        It repeatedly checks for user events,
        and uses 'manageEvents' to respond to them.
        '''
        self.setup()

        self.currentPage = 'topic selector page' # Used to determine whether to remain in the game loop or to break form it.
        
        # The topics that the user had selected before entering the page. 
        # Allows the selected topics to revert back to the original, when the user left-clicks the back buttton.
        self.previousTopics = currentTopics.copy() 
        
        # These are the live, changing topics that the user has selected.
        # This list is returned back to the flashcard page when the user left-clicks the 'get cards' button.
        self.currentTopics = currentTopics 
        
        while self.currentPage == "topic selector page": # Stay in game loop until the current page changes.
            for event in pygame.event.get(): # Loop through every event in the events queue.
                self.manageEvents(event) # Respnond to the event.

        return self.currentTopics # Returns the new current page, allowing the main function to determine which page to open next.
