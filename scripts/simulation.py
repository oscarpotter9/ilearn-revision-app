
import pygame

class Simulation:
    '''
    Responsible for pipelining the operations of the Fetch-Decode-Execute cycle simulation.
    Most methods represent an operation such as register value change.
    Most methods return the next operation to be carried out.
    '''
    def __init__(self, RAM, GUI):
        
        self.pc = 0 # Program Counter
        self.acc = 0 # Accumulator
        self.mar = 0 # Memory Address Register
        self.mdr = 0 # Memory Data Register
        self.cir = 0 # Current Instruction Register
        
        self.userInput = [] # Stores the contents of the input box.
        
        self.ram = RAM # Random Access Memory
        self.GUI = GUI # LMCGUI object - used for display of registers, memory locations, inputs, outputs.
        
        self.GUI.loadRegister(self.pc, 'pc')
        
    def setMarToPc(self):
        '''
        The first sage of the simulation.
        Copies the value of the PC to the MAR.
        '''
        # Reset opcode and operand to signify that program is in the fetch stage.
        self.opcode = None 
        self.operand = None
        self.mar = self.pc 
        self.GUI.loadRegister(self.mar, 'mar') # Display value in the MAR.
        return self.getFromRam # Next operation is to retrieve mavlue from RAM into MDR.
    
    def getFromRam(self):
        '''
        Uses the value in the MAR to determine which memory location to access.
        Copies value from RAM into MDR.
        The next operation to carry out is determined by the current opcode.
        '''
        self.mdr = self.ram[self.mar]
        self.GUI.loadRegister(self.mdr, 'mdr') # Display value in the MDR.
        
        if self.opcode is None: # If the program is in the fetch stage.
            return self.setCirToMdr # Next operation is to copy MDR into the CIR.
        elif self.opcode == 1: # 1 represents 'ADD' mnemonic.
            return self.addToAcc
        elif self.opcode == 2: # 2 represents 'SUB' mnemonic.
            return self.subFromAcc
        elif self.opcode == 5: # 5 represents 'LDA' mnemonic.
            return self.loadToAcc
    
    def setCirToMdr(self):
        '''
        Sets the CIR to the value of the MDR.
        Next operation is to increment the Program Counter.
        '''
        self.cir = self.mdr
        self.GUI.loadRegister(self.cir, 'cir') # Display value in CIR.
        self.GUI.highlightLine(self.pc) # Highlight the corresponding line in the text editor.
        return self.incrementPc
    
    def incrementPc(self):
        '''
        Increases the value of the Program Counter by 1 to point to the next instruction.
        Next operation is to execute the instruction that is in the CIR.
        '''
        self.pc += 1
        self.GUI.loadRegister(self.pc, 'pc')# Display value in PC.
        return self.executeProcess # Return the next operation.
  
    def executeProcess(self):
        '''
        This method carries out the first operation of the currently executed instruction.
        Then it reutrns the next operation of the currently executed instruction.
        The return value and operation to carry out is dependant on the opcode.
        '''
        self.opcode = self.cir // 100 # Opcode is the first digit of the CIR.
        
        if self.opcode == 0: # 0 means the program must HALT.
            return 'halt' # Return value used by the LMCPage class to end the simulation.

        self.operand = self.cir % 100 # Operand is the final 2 digits of the CIR.
        
        if self.opcode in (1, 2, 3, 5): # If the instruction is ADD, SUB, STA or LDA.
            self.setMarToOperand() # Set the value of the MAR to the Operand.
            
            if self.opcode in (1, 2, 5): # If the instruction is ADD, SUB or LDA.
                return self.getFromRam # Set MDR to value in RAM in the address of the MAR..
        
            elif self.opcode == 3: # If the the instruction is STA.
                return self.setMdrToAcc # Set the MDR to the value of the Accumulator.
        
        # Only branch if instruction is (BRA), (BRZ and Accumulator is 0) or (BRP and Accumulator is greater than or equal to 0).
        elif (self.opcode == 6) or (self.opcode == 7 and self.acc == 0) or (self.opcode == 8 and self.acc >= 0):
            self.branch() # Set the program counter to the operand.

        elif self.opcode == 9: # If the instruction is an Input or Output.
            if self.operand == 1: # Input
                self.GUI.displayInputPrompt() 
                return self.getUserInput 
            elif self.operand == 2: # Output
                self.GUI.displayOutput(self.acc)
            elif self.operand == 22: # Output Character
                self.GUI.displayOutput(chr(self.acc))

        return self.setMarToPc # Start the next FDE cycle if instruction is: BRA, BRZ, BRP, OUT, OTC
        
    def setMarToOperand(self):
        '''
        Sets the value of the MAR to the operand.
        Allows the program to access a specific RAM location.
        '''
        self.mar = self.operand
        self.GUI.loadRegister(self.mar, 'mar') # Display value in MAR.

    def getUserInput(self, event):      
        '''
        This method is called repeatedly until the user enters an input.
        'event' is an object that stores information about the nature of the user's event.
        '''
        if event.type == pygame.KEYDOWN: # If the user has pressed a key on the keyboard.
            if pygame.K_0 <= event.key <= pygame.K_9: # If the key is a number key.
                
                # Only add the digit if the input box is not full.
                if len(self.userInput) < 3: # Max Size is 3 digits.
                    self.userInput.append(chr(event.key))
                    
            elif event.key == pygame.K_BACKSPACE: # If the key is the backspace key.
                if len(self.userInput) > 0: # Cannot delete delete a character if there is none.
                    self.userInput.pop()
                    
            # If the user has pressed the return key and the user input is not empty.
            elif event.key == pygame.K_RETURN and self.userInput != []: 
                return self.setMdrToInput # Set the MDR to the value the user has inputted.
            
            self.GUI.displayUserInput(''.join(self.userInput)) # Redisplay the updated user input.
  
        return self.getUserInput
    
    def setMdrToInput(self):
        '''
        Called after the user has entered an input.
        Next operation is to store the value in the ACC.
        '''
        self.mdr = int(''.join(self.userInput)) # Set the value of the MDR value the user has inputted.
        self.GUI.loadRegister(self.mdr, 'mdr') # Display value in MDR

        self.userInput = [] # Reset the user input.
        self.GUI.hideUserInput() # Hide the user input.
        self.GUI.hideInputPrompt() # Hide the input prompt.
        return self.loadToAcc 
        
    def setMdrToAcc(self):
        '''
        Sets the MDR to the value of the Accumulator.
        Called for the STA instruction.
        '''
        self.mdr = self.acc
        self.GUI.loadRegister(self.mdr, 'mdr')
        return self.storeInRam
    
    def storeInRam(self):
        '''
        Stores the value of the MDR in RAM in the memory location of the MAR.
        Called for the STA instruction.
        '''
        self.ram[self.mar] = self.mdr
        self.GUI.loadRAMCell(self.mdr, self.mar)
        return self.setMarToPc

    def addToAcc(self):
        '''
        Adds the value in the MDR to the ACC.
        Called for the ADD instruction.
        '''
        self.acc = self.acc + self.mdr 
        
        # Ensures that values do not exceed 3 digits
        if self.acc > 999: 
            self.acc = int(str(self.acc)[1:]) # Remove the first digit of the positive number
        elif self.acc < -99:
            self.acc = -int(str(self.acc)[2:]) # Remove the first digit of the negative number

        self.GUI.loadRegister(self.acc, 'acc')
        return self.setMarToPc # Next FDE cycle
        
    def subFromAcc(self):
        '''
        Subtracts the value of the MDR from the ACC.
        Called for the SUB instruction.
        '''
        self.acc = self.acc - self.mdr

        # Ensures that values do not exceed 3 digits
        if self.acc > 999:
            self.acc = int(str(self.acc)[1:]) # Remove the first digit of the positive number
        elif self.acc < -99:
            self.acc = -int(str(self.acc)[2:]) # Remove the first digit of the negative number

        self.GUI.loadRegister(self.acc, 'acc')
        return self.setMarToPc # Next FDE cycle
       
    def loadToAcc(self):
        '''
        Sets the value of the ACC to the value of the MDR.
        Called for the LDA instruction.
        '''
        self.acc = self.mdr
        self.GUI.loadRegister(self.acc, 'acc')
        return self.setMarToPc # Next FDE cycle
    
    def branch(self):
        '''
        Branches by setting the PC to the value of the operand.
        Cllaed for the BRA, BRZ and BRP instructions.
        '''
        self.pc = self.operand
        self.GUI.highlightLine(self.pc)
        self.GUI.loadRegister(self.pc, 'pc')
