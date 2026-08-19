
# Third-party libraries
import pygame
from pygame import image, display

# Custom Made Modules
from scripts.button import Button # Class used to carry out button animations and actions.
from scripts.flash_card_page_gui import FlashCardPageGUI # Class used to handle the graphical elements of the Flash Card Page
from scripts.question_list import QuestionList # Class used to manage the questions that can be used to display flashcards.
from scripts.topic_selector_page import TopicSelectorPage # Class used to switch to and manage the Topic Selector Page.

class FlashCard:
    '''
    questionID is used to queery the database
    score is used to determine the probability of the question being chosen
    question and answer is the information displayed to the user
    topicCode used for so that only flashcards on the topic chosen by the user can be shown
    side attribute is used so that the program knows whehter to display the question or the answer
    '''
    def __init__(self, questionObject):
        self.questionID = questionObject.questionID
        self.question = questionObject.question
        self.answer = questionObject.answer
        self.topicCode = (questionObject.paper, questionObject.unit, questionObject.topic)
        self.score = questionObject.score
        self.side = 'question'
        
    # changes the current side of the flashcard
    def setSide(self, side):
        self.side = side
        
    # returns the current side of the flashcard
    def getSide(self):
        return self.side
    
    # returns the flashcards score
    def getScore(self):
        return self.score
    
    # changes the score of the flashcard
    def setScore(self, score):
        self.score = score
        
    # returns the question
    def getQuestion(self):
        return self.question
    
    # returns the answer
    def getAnswer(self):
        return self.answer
    
    def getTopicCode(self):
        return self.topicCode
    
    def getQuestionID(self):
        return self.questionID

class FlashCardPage:
    '''
    - Manages the user events using a game loop whilst in the Flash Card Page
    - Responds to user events using the FlashCardPageGUI object.
    - Allows access and score flashcards.
    - Allows the user to access the Topic Selector Page.
    '''
    def __init__(self, surface):
        
        self.questionObjectList = QuestionList() # The list of question objects that contain the data necessary to display the flashcards.

        # Dictionary that stores Button objects.
        # Iterated through by 'manageEvents' to determine which button has been pressed and then calls out the corresponding method.
        # Button objects responsible for button animations.
        self.buttons = {
                        'exit_button':         Button(self.exitApp, 1197, 15, 1197, 15, 1259, 82, image.load(r'images\unpressed_buttons\exit.png'), image.load(r'images\pressed_buttons\exit.png')),
                        'back_button':         Button(self.back, 1126, 15, 1126, 15, 1188, 82, image.load(r'images\unpressed_buttons\back.png'), image.load(r'images\pressed_buttons\back.png')),
                        'select_topic_button': Button(self.selectTopic, 0, 0, None, None, None, None, image.load(r'images\unpressed_buttons\select_topic.png'), image.load(r'images\pressed_buttons\select_topic.png'), 'select_topic'),
                        'next_button':         Button(self.nextFlashCard, 915, 651, 915, 651, 1039, 737, image.load(r'images\unpressed_buttons\next.png'), image.load(r'images\pressed_buttons\next.png')),
                        'previous_button':     Button(self.prevFlashCard, 237, 651, 237, 651, 361, 737, image.load(r'images\unpressed_buttons\previous.png'), image.load(r'images\pressed_buttons\previous.png')),
                        'flip_button':         Button(self.flipFlashCard, 119, 268, 127, 268, 236, 530, image.load(r'images\unpressed_buttons\flip.png'),image.load(r'images\pressed_buttons\flip.png'))
                        }
        
        # List that stores the ScoreButton objects.
        # Iterated through by 'manageEvents' to determine which button has been pressed and then calls out the corresponding method.
        # Stored seperately to the other buttons as they need to be handled differently.
        self.scoreButtons = [
                        Button('cursing_face', 397, 662, 397, 662, 460, 726, image.load(r'images\unpressed_buttons\cursing_face.png'), image.load(r'images\pressed_buttons\cursing_face.png'), 'circle'),
                        Button('fuming_face', 467, 662, 467, 662, 530, 726, image.load(r'images\unpressed_buttons\fuming_face.png'), image.load(r'images\pressed_buttons\fuming_face.png', 'circle')),
                        Button('angry_face', 537, 662, 537, 662, 600, 726, image.load(r'images\unpressed_buttons\angry_face.png'), image.load(r'images\pressed_buttons\angry_face.png'),'circle'),
                        Button('neutral_face', 607, 662, 607, 662, 670, 726, image.load(r'images\unpressed_buttons\neutral_face.png'), image.load(r'images\pressed_buttons\neutral_face.png'), 'circle'),
                        Button('smiling_face', 677, 662, 677, 662, 740, 726, image.load(r'images\unpressed_buttons\smiling_face.png'), image.load(r'images\pressed_buttons\smiling_face.png'), 'circle'),
                        Button('grinning_face', 747, 662, 747, 662, 810, 726, image.load(r'images\unpressed_buttons\grinning_face.png'), image.load(r'images\pressed_buttons\grinning_face.png'), 'circle'),
                        Button('beaming_face', 816, 662, 816, 662, 880, 726, image.load(r'images\unpressed_buttons\beaming_face.png'), image.load(r'images\pressed_buttons\beaming_face.png'), 'circle'),         
                        ]
        
        self.topicSelectorPage = TopicSelectorPage(surface) # Object used to switch to and manage the Topic Selector Page.
        self.GUI = FlashCardPageGUI(self.buttons, self.scoreButtons, surface)

        self.pointer = 0 # Points to the currently accessed flashcard.
      
        self.currentTopics = [] # Currently selected topic codes by the user.
        self.flashCardMemory = [] # Stores the flashcard objects in the order they have been accessed. 'pointer' attribute represents an index of this list.
        
        self.generateFlashCard() # Generate the first flashcard.
        self.flashCard = self.flashCardMemory[self.pointer] # Set the first flashcard.

    def exitApp(self):
        '''
        This method is called when the exit button is left-clicked.
        It sets currentPage to None, which causes the program to break from the Flash Cards Page loop,
        and the main game loop, causing the program to terminate.
        '''
        self.currentPage = None
            
    def back(self):
        '''
        This method is called when the back button is left-clicked.
        It sets currentPage to 'main menu page', which causes the program to break from the Flash Cards Page loop,
        and returns currentPage to the main game loop, which causes the program to open the Main Menu Page.
        '''
        self.currentPage = 'main menu page'

    def selectTopic(self):
        '''
        This method is called when the Select Topic button is left-clicked.
        It calls the 'run' method of the 'topicSelectorPage' object, which transitions the program to the Topic Selector Page,
        by entering its game loop.
        '''
        self.currentTopics = self.topicSelectorPage.run(self.currentTopics)
        # Once the topic selector page is broken out of.
        self.GUI.loadBackground() # Redisplay the background.
        self.GUI.loadButtons() # Redisplay the buttons.
        self.pointer = len(self.flashCardMemory) - 1 # Move back to most recently generated flashcard.
        self.questionObjectList.setRefinedList(self.currentTopics) # Refine the list of available questions to be tested on.
        self.nextFlashCard() # Get a new flashcard.

    def nextFlashCard(self):
        '''
        This method is called when the user left-clicks the 'next' button.
        It generates a new flashcard and displays it to the user.
        '''
        self.flashCard.setSide('question') # Set the previous flashcard back to the question side.
        self.pointer += 1 # Point to the next flashcard in the list.
        
        if self.pointer == len(self.flashCardMemory): # If the pointer points beyond the most recently generated flashcard.
            self.generateFlashCard() # Generate a flashcard for the pointer to point to.
            
        # Set and display the current flashcard.
        self.flashCard = self.flashCardMemory[self.pointer]
        self.GUI.displayFlashCard(self.flashCard)
        
    def prevFlashCard(self):
        '''
        This method is called when the user left-clicks the 'previous' button.
        It decreases the 'pointer' by 1 to display the previous flashcard from 'flashCardMemory'
        '''
        self.flashCard.setSide('question') # Set the previous flashcard back to the question side.
        if self.pointer != 0: # Cannot access previous flashcards if there are not any to access.
            self.pointer -= 1 # Point to the previous flashcard.
            self.flashCard = self.flashCardMemory[self.pointer] # Set current flashcard.
            self.GUI.displayFlashCard(self.flashCard) # Display current flashcard.
            
    def flipFlashCard(self):
        '''
        This method is called when the user left-clicks the 'flip' button.
        It switches the side of the flashcard and then redisplays it.
        '''
        # Switch the side of the flashcard.
        if self.flashCard.side == 'question':
            self.flashCard.setSide('answer')
        else:
            self.flashCard.setSide('question')
        self.GUI.displayFlashCard(self.flashCard) # Redisplay the flashcard.

    def updateScore(self, score):
        '''
        This method is called when the user left-clicks a score button.
        'score' --> Integer between 0 and 6 which represents the score button that the user has left-clicked.
        '''
        self.flashCard.setScore(score) # Set the score attribute of the flashcard to the score that has been ledt-clicked.
        self.questionObjectList.updateScore(score, int(self.flashCard.getQuestionID())) # Update the score within the questionObjectList
        self.GUI.displayScore(score) # Display the newly selected score.
        
    def generateFlashCard(self):
        '''
        This method is used to generate a random flashcard.
        The flashcard cannot be generated if it has already appeared in the previous 5 flashcards.
        '''
        valid = False 
        prevFlashcards = self.flashCardMemory[-5:] # Next flashcard cannot be equal to one of the previous 5.
        while not valid: # Repeat until a valid flashcard has been generated.
            valid = True 
            questionObject = self.questionObjectList.getRandomQuestion() # Get a random question from the database.
            
            for flashcard in prevFlashcards: # For each of the previous 5 flashcards.
                if flashcard.getQuestionID() == questionObject.getQuestionID(): # If the generated flashcard is the same as one of the previous flashcards.
                    valid = False # Stay in the loop.
                    
        self.flashCardMemory.append(FlashCard(questionObject)) # Once a valid flashcard has been found, add it to he end of flashcard memory.
        
    def manageEvent(self, event, x, y):
        '''
        Loops through each button to determine which one has been left-clicked by the user.
        Calls the corresponding method if the user has left-clicked one.
        The 'event' object contains information about the nature of the event.
        The 'x' and 'y' variables are integers that describe the position of the users mouse cursor on the window.
        '''
        if event.type == pygame.MOUSEBUTTONDOWN: # If the user has pressed a mouse button.
            if event.button == 1: # If the user has left-clicked.
            
                for button in self.buttons.values(): # Loop through each button, discluding the score buttons.
                    if button.isClicked(x, y): # If the user's mouse pointer is over the button.

                        # Carry out button animation. If the user's mouse pointer is still over the button at the moment of release.
                        if button.hold(self.GUI.surface): 
                            button.method() # Call the corresponding button method.
                   
                for button in self.scoreButtons: # Loop through each score button.
                    if button.isClicked(x, y): # If the user's mouse pointer is over the button.
                        self.updateScore(self.scoreButtons.index(button)) # Update the score of the flashcard.

    def setup(self):
        self.GUI.loadBackground()
        self.GUI.loadButtons()
        self.GUI.displayFlashCard(self.flashCard) # Display the flashcard to the user.

    def run(self, currentPage):
        '''
        This method is responsible for carrying out the game loop, which processes each user event.
        The game loop is only broken out of when the user left-clicks a button that changes the value of the 'currentPage' attribute.
        Otherwise, the program continues to wait for user events.
        '''
        
        self.setup()
        self.currentPage = currentPage

        while self.currentPage == 'flash card page': # Only break out of the game loop when 'currentPage' changes.
            x, y = pygame.mouse.get_pos() # Cooridnates of the user's mouse pointer.
            for event in pygame.event.get(): # Loop through the most recent events.
                self.manageEvent(event, x, y) # Respond to the user event.

        self.questionObjectList.updateFile() # Write the new scores to the database.
         
        return self.currentPage # Returns the new current page, allowing the main function to determine which page to open next.



