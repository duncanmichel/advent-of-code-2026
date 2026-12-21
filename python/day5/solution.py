#!/usr/bin/python3
import logging
import sys
from io import IOBase
#import re 
import math
#from dataclasses import dataclass
from pprint import pprint

TESTING_STATE = False
SUBMIT = True
logging_level = logging.DEBUG if TESTING_STATE else logging.INFO
logging.basicConfig(level=logging_level)
PART1 = 1
PART2 = 2
P1_SOLUTION = 4268
P2_SOLUTION = 35332647

# custom constants


class Solver:
    def __init__(self):
        test_filename = "input.test"
        live_filename = "input"
        self.input_filename = live_filename if SUBMIT else test_filename

    def processInput(self,input_file):
        assert isinstance(input_file, IOBase)
        logging.info("'processInput' Not Implemented")
        return None
    
    def readInput(self):
        try:
            with open(self.input_filename,'r') as input_file:
                processed = self.processInput(input_file)
            return processed
        except FileNotFoundError as e:
            logging.error(f"FileNotFoundError: {e}")
            sys.exit(1)
        except Exception as e:
            logging.error(f"General Error: {e}")
            sys.exit(1)
    
    def workSolution(self,processed_input,initialization):
        assert processed_input == None
        assert initialization == 0
        logging.info("'workSolution' Not Implemented")
        return None
    
    def testInput(self,solution,initialization) -> bool:
        assert solution == None
        assert initialization == 0
        logging.info("'testInput' Not Implemented")
        return False
    
    def solve(self,initialization):
        solution = self.workSolution(self.readInput(),initialization) if initialization != 0 else None
        #testing
        if TESTING_STATE:
            try:
                assert self.testInput(solution,initialization)
                logging.debug("TEST PASSED")
            except:
                logging.error("TEST FAILURE")

        logging.info(f"Solution: {solution}")

class ContextualSolver(Solver):
    def __init__(self):
        super().__init__()

    def processInput(self,input_file):
        processed = list(map(str.strip,input_file.readlines()))[0].split()
        return processed # will be passed as first argument to workSolution

    def testInput(self,solution:int,starter_val:int) -> bool:
            if starter_val == PART1:
                return solution == P1_SOLUTION # expected result of part 1 test
            return solution == P2_SOLUTION # expected result of part 2 test
    
    def workSolution(self,processed_input:list, starter_val:int) -> int:
        solution = [0]
        buttons = processed_input
        logging.debug(f"Buttons: {buttons}")
        solution = solution + self.testButtonDepth(buttons,0,3) if starter_val == 1 else self.findAllValues(buttons,0)
        return sum(list(set(solution)))

    def testButtonDepth(self,buttons:list,currentVal:int,depth:int) -> list:
        valsReached = []
        
        for button in buttons:
            valsReached.append(self.evalButton(button,currentVal))
        #logging.debug(f"Depth {depth} on value {currentVal}: got vals {valsReached}")
        if depth == 1:
            return valsReached
        else:
            nextLayer = []
            for val in valsReached:
                nextLayer += self.testButtonDepth(buttons,val,depth-1)
            return valsReached + nextLayer

    def findAllValues(self,buttons:list,currentVal:int) -> list:
        foundVals = [currentVal]
        additionalVals = [currentVal]
        while additionalVals != []:
            lastRun = [x for x in additionalVals]
            additionalVals = []
            for val in lastRun:
                for button in buttons:
                    candidateVal = self.evalButton(button,val)
                    if candidateVal not in foundVals:
                        additionalVals.append(candidateVal)
            additionalVals = list(set(additionalVals))
            foundVals += additionalVals
        return foundVals

    def evalButton(self,button:str,currentVal:int) -> int:
        button = button.strip("[]")
        #logging.debug(f"eval {button} on value {currentVal}")
        if button == 'oct': # ["oct"]
            newVal = int(oct(currentVal)[2:])
        elif button == 'bksp': # ["bksp"]
            newVal = currentVal // 10
        elif len(button) == 1: # ["A"]
            newVal = currentVal * 10 + int(button)
        elif button.startswith('*'):
            newVal = currentVal * int(button[1:])
        elif button.startswith('/'):
            newVal = currentVal // int(button[1:])
        elif '->' in button:
            newVal = int(str(currentVal).replace(button[0],button[-1]))
        else:
            logging.debug("[ERR] Problematic button")
            newVal = currentVal
        return newVal if newVal <= 9999 else currentVal

        
    
    



def main():
    todaySolver = ContextualSolver()
    logging.info(f"Solving Part 1 with starter value {PART1}")
    todaySolver.solve(PART1)
    logging.info(f"Solving Part 2 with starter value {PART2}")
    todaySolver.solve(PART2)
    
if __name__ == "__main__":
    main()