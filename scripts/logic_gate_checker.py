import numpy as np # Third-party library used for effiecint array handling

class LogicGateChecker:
    '''
    Feeds image data through a neural network to determine which gate has been drawn.
    '''
    def __init__(self):
        self.gates = ['And', 'Or', 'Not']
        self.weights = self.loadWeights()
        self.biases = self.loadBiases()

    def loadWeights(self):
        '''
        This method loads in weights of a pretrained neural network from a csv file.
        It reshapes the 1D array into an array of 2D arrays (3D array).
        This array represents the edges that connect the nodes of the neural network.
        '''
        with open(r'data\weights.txt', 'r') as weightsFile:
            weightsArr = np.array(weightsFile.readline().split(','), dtype=float) # Load entire weights file. 
        
        # Convert 1D array into array of matrices.
        weights1 = weightsArr[:32000].reshape(8, 4000) # Weights that connect the input layer to the first hidden layer.
        weights2 = weightsArr[32000:32064].reshape(8, 8) # Weights that connect the first hidden layer to the second.
        weights3 = weightsArr[32064:32128].reshape(8, 8) # Weights that connect the second hidden layer to the third.
        weights4 = weightsArr[32128:].reshape(3, 8) # Weights that connect the third hidden layer to the output layer.
        weights = [weights1, weights2, weights3, weights4] # Array of weights
    
        return weights
    
    def loadBiases(self):
        '''
        This method loads in biases of a pretrained neural network from a csv file.
        It reshapes the 1D array into an array of arrays (2D array).
        This array represents the threshold values of each node of the neural network.
        '''
        with open(r'data\biases.txt', 'r') as biasesFile:
            biasesArr = np.array(biasesFile.readline().split(','), dtype=float) # Load entire biases file.
            
        # Convert 1D array into array of arrays.
        biases1 = biasesArr[:8] # Hidden layer 1
        biases2 = biasesArr[8:16] # Hidden layer 2
        biases3 = biasesArr[16:24] # Hidden layer 3
        biases4 = biasesArr[24:] # Output layer

        biases = [biases1, biases2, biases3, biases4] # Array of biases
        
        return biases
    
    def check(self, userInput, correctAnswer): 
        '''
        This method is called when the user left-clicks the check button.
        It uses the user's image data to determine which gate they have drawn,
        and outputs True if it is the same as the correct answer, otherwise returns False.
        'userInput' --> Image data 1D array of 1s and 0s. Size 4000.
        'correctAnser' --> String that specifies the logic gate the user is supposed to draw.
        '''
        a = userInput # Input layer activations
        for b, w in zip(self.biases, self.weights): # Loops through each layer, getting the biases vectors and weight matrices 
            a = self.sigmoid(np.dot(w, a)+b) # Next layer activations
            
        if self.gates[np.argmax(a)] == correctAnswer: # If the users answer is correct
            return True
        else:
            return False
    
    def sigmoid(self, z):
        '''
        'z' bigger than 0 converge to 1.
        'z' less than 0 converge to 0.
        '''
        return 1 / (1 + np.exp(-z))
