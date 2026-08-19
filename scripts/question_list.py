
import random

class QuestionInfo:
    '''
    Class with the purpose to store information about each questions
    questionID is used to queery the database
    paper, unit and topic attributes are used to refine the list for a users selected topic
    seen describes whether the question has been seen by the user or not
    score is used to determine the probability of the question being chosen
    question and answer is the information displayed to the user
    '''
    def __init__(self,questionID, paper, unit, topic, score, question, answer):
        self.questionID = questionID
        self.paper = paper
        self.unit = unit
        self.topic = topic
        self.score = score
        self.question = question
        self.answer = answer[:-1]
        
    # return the question
    def getQuestion(self):
        return self.question
    
    # return the answer
    def getAnswer(self):
        return self.answer
    
    # return the information about the topic
    def getTopicCode(self):
        return [self.paper, self.unit, self.topic]
    
    # return the question ID
    def getQuestionID(self):
        return self.questionID
    
    # return the score
    def getScore(self):
        return self.score
    
    # set the score
    def setScore(self, score):
        self.score = score

class QuestionList:
    '''
    Organises the list of questions for the flashcard page to easily retrieve.
    Allows the flaschard to retrieve random questions based off of each question score.
    Ensures that the database is updated after the user leaves the flashcard page.
    '''
    def __init__(self):
        #Initialises the Question Lists
        self.setQuestionRecordList() 
        self.setQuestionObjectList()
        self.refinedList = self.questionObjectList.copy() # Starts unrefined.

    def setQuestionObjectList(self): 
        '''
        Converts the list of records into a list of question objects for data encapsulation.
        '''
        questionObjectList = []
        for question in self.questionRecordList: # Instantiates a questionInfo object for each question in the question list
            questionObjectList.append(QuestionInfo(question[0], question[1], question[2], question[3], 
                                                   question[4], question[5], question[6]))
            
        self.questionObjectList = questionObjectList
        
    def setQuestionRecordList(self):
        '''
        Reads the database and converts into a 2D array.
        '''
        with open(r'data\question_info.csv','r') as questionsFile:
            questionRecordList = questionsFile.readlines() # Adds each record to a list.

        for i in range(len(questionRecordList)): 
            questionRecordList[i] = questionRecordList[i].split(',') # Seperates each record into its own list which makes it 2D.
            
        self.questionRecordList = questionRecordList
     
    def setRefinedList(self, topicCodeList):
        '''
        Uses a list of topic codes to refine questionObjectList.
        Every question that does not topic code that is in 'topicCodeList.
        '''
        refinedList = [] # Refined List to be added to.
        
        if topicCodeList == []: # If there are no specified topics.
            refinedList = self.questionObjectList.copy() # Use every question.
        else:
            for question in self.questionObjectList: # Loop through each question.
                questionTopicCode = ".".join(question.getTopicCode()) # Convert into code format.
                if questionTopicCode in topicCodeList: # If the topic code of the question is in the topicCodeList.
                    refinedList.append(question) # Add to refined list
                  
        self.refinedList = refinedList # Set refinedList
    
    def getDraws(self, score):
        '''
        Convert user given score into a number of draws for a question.
        '''
        return 2**(10-int(score))

    def getRandomQuestion(self):
        '''
        Uses the scores of each question to generate a question from the refined list.
        '''
        drawsList = [] # Represents the weights for each flashcard.

        for question in self.refinedList: # For each question in the refined list.
            draws = self.getDraws(question.getScore()) # Generates the number of draws the question will get.
            drawsList.append(draws)
            
        randomQuestion = random.choices(self.refinedList, weights = drawsList)[0] # Generates the random question based off of the draws.
        
        return randomQuestion # Return to FlashCardPage
            
    def updateScore(self, score, questionID):
        '''
        This updates the questions score in the data structure and not the database.
        '''
        # Change the score attribute to the updated score
        self.questionRecordList[questionID][4] = str(score)
        self.questionObjectList[questionID].setScore(score)    
           
    def updateFile(self):
        '''
        This rewrites each question to the database. Used to permentantly store the updated scores once the user exits the Flash Card Page.
        '''
        questionRecordList = []
        for i in range(len(self.questionRecordList)): # For each question.
            questionRecordList.append(','.join(self.questionRecordList[i])) # Convert back into csv format

        with open(r'data\question_info.csv', 'w') as questionsFile: # Open database to write.
            questionsFile.writelines(questionRecordList) # Add the data back to the database
