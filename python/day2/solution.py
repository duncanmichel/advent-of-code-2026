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
P1_SOLUTION = [16,11,30,35]
P2_SOLUTION = [32,33,55,103]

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
        processed = [line.strip() for line in input_file.readlines()]
        return processed # will be passed as first argument to workSolution

    def testInput(self,solution:int,starter_val:int) -> bool:
        if starter_val == PART1:
            return solution == P1_SOLUTION # expected result of part 1 test
        return solution == P2_SOLUTION # expected result of part 2 test

    def workSolution(self,processed_input:list, starter_val:int) -> int:
        solution = []
        logging.debug(processed_input)
        for prog in processed_input:
            solution.append(self.measure(prog) if starter_val == PART1 else self.maximize(prog))
        
        return solution
    
    def measure(self,program:str) -> int:
        dist = 0
        start = 'r'
        for inst in program:
            dist += self.jump(start,inst)
            start = inst
        return dist

    def maximize(self,program:str) -> int:
        dist = 0
        pattern = "oygbvr"
        start = 'r'
        for inst in pattern[::-1]:
            if inst in program:
                if inst != start:
                    dist += self.jump(start,inst)
                    dist += (program.count(inst) - 1) * 6
                else:
                    dist += program.count(inst) * 6
                start = inst
                logging.debug(f'inst: {inst}, new dist: {dist}')
        return dist
    
    def jump(self,start_pos:str,instruct:str) -> int:
        pattern = "roygbv"
        if start_pos == instruct:
            return 6
        return (pattern.index(instruct) - pattern.index(start_pos)) % 6
        


    
def main():
    todaySolver = ContextualSolver()
    logging.info(f"Solving Part 1 with starter value {PART1}")
    todaySolver.solve(PART1)
    logging.info(f"Solving Part 2 with starter value {PART2}")
    todaySolver.solve(PART2)
    
if __name__ == "__main__":
    main()