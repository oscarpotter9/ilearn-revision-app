class Assembler:
    '''
    This class is used to assemble user code into RAM.
    Uses the Little Man Computer Instruction Set.
    Invalid command words will stop translation and set the line to '000'.
    Invalid operands are set to '00'.
    4 or more digit operands are truncated from the front.
    '''
    def __init__(self, code):
        # A dictionary used to look up the numeric codes for each command word 
        self.commandDict = {
            'HLT': '0', 'ADD': '1', 'SUB': '2', 'STA': '3', 
            'LDA': '5', 'BRA': '6', 'BRZ': '7', 'BRP': '8', 
            'INP': '9', 'OUT': '9', 'OTC': '9', 'DAT': ''
        }
        # Dictionary used to look up the operands of the Input and Output command words.
        self.ioOperand = {'INP': '01', 'OUT': '02', 'OTC': '22'}
        self.tokenTable = [] # Stores the tokenised code, line by line.

        self.code = code # Code to be translated.
        self.ram = [0 for i in range(100)] # 100 zeros to reset RAM.
   
    def twoDigits(self, num): 
        '''    
        Returns the last 2 digits of a number if it is longer than 2 digits.
        Fills a number with zeros if it is less than 2 digits.
        Ensures that operands remain 2 digits long.
        '''
        num = str(num)
        while len(num) < 2: # Add leading zeros until length is 2.
            num = '0' + num
        while len(num) > 2: # Remove leading digits until length is 2.
            num = num[1:]
        return num
    
    def threeDigits(self, num): 
        '''    
        Returns the last 3 digits of a number if it is longer than 3 digits.
        Fills a number with zeros if it is less than 3 digits.
        Ensures that data remains 3 digits long.
        '''
        num = str(num)
        while len(num) < 3: # Add leading zeros until length is 3.
            num = '0' + num
        while len(num) > 3:
            num = num[1:] # Remove leading digits until length is 2.
        return num

    def lexicalAnalysis(self):
        '''
        Converts each line into a token with 3 parts:
            - Command Word
            - Label
            - Operand
        '''
        for line in self.code:
            line = ''.join(line).upper() # Convert list back to string and make uppercase. LMC is not case sensitive.
            line = line.replace(' ', '') # Remove white spaces.
            
            found = False # Command word is not found yet.
            for command in self.commandDict.keys(): # Search for a valid command word.
                index = line.find(command) # Index of first letter of command word, -1 if not found.
                
                if index != -1: # if a command word is found.
                    found = True 
                    if command in ('INP', 'OUT', 'OTC'): # if command word is input/output
                        # Convert to token with operand from 'ioOperand'.
                        # Token(label, command word, operand)
                        # Label is the text that comes before the command word.
                        token = Token(line[:index], command, self.ioOperand[command])
                    else:
                        # Operand is the text that comes after the command word.
                        token = Token(line[:index], command, line[index + 3:]) # operand is specified by the user
                    break
            if not found: # If there is no valid command word.
                token = Token(None, None, None) # None is used by code generator to identify errors.

            self.tokenTable.append(token) # Add to token table        
        
    def assemble(self):
        '''
        This method is called from the LMCPage class.
        Returns RAM with translated code stored in it.
        '''
        self.lexicalAnalysis() # Tokenise into token table
        
        labelList = [token.getLabel() for token in self.tokenTable] # List of labels to resolve cross references
        address = 0 # First RAM cell 
        
        for token in self.tokenTable: # For each line.
            operand = token.getOperand() # Get the operand.
            
            if operand is None: # Operand can only be None if there is no valid command word in the line.
                break # Stop assembling the program
            
            elif operand.isnumeric(): # If the operand is an integer.
                if token.getCommand() != 'DAT': # If the command word is not DAT.
                    if int(operand) < 0 or int(operand) > 99: # Operand must be within 0 and 99.
                        operand = 0 # Set operand to default value of 0 if outside of range.
                    
            elif operand in labelList: # If the operand references a label.
                operand = labelList.index(operand) # Set the operand to the line number of that label.
                
            else:
                operand = 0 # Set operand to 0 if it is neither an integer of in 'labelList'.
            
            # ---------------------- Code Generation -----------------------
            if token.getCommand() != 'DAT': 
                instruction = self.commandDict[token.getCommand()] + self.twoDigits(operand) # First digit is the command word and second 2 digits are the operand.
            else: 
                instruction = self.threeDigits(operand) # All 3 digits represent data is command word is 'DAT'.
            # --------------------------------------------------------------
            
            self.ram[address] = int(instruction) # Add numeric code to RAM.
            address += 1 # Next address
            
        return self.ram
        
class Token:
    '''
    Stores tokenised versions of the code during translation.
    Each token object represent one line of code.
    '''
    def __init__(self, label, command, operand):
        self.label = label
        self.command = command
        self.operand = operand
        
    def getLabel(self):
        return self.label
    
    def getOperand(self):
        return self.operand
    
    def getCommand(self):
        return self.command