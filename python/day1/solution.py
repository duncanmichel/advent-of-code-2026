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
P1_SOLUTION = 186276
P2_SOLUTION = 193050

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
        processed = list(map(int,input_file.readlines()))
        #logging.debug(processed)
        return processed # will be passed as first argument to workSolution

    def testInput(self,solution:int,starter_val:int) -> bool:
        if starter_val == PART1:
            return solution == P1_SOLUTION # expected result of part 1 test
        return solution == P2_SOLUTION # expected result of part 2 test
    
    def workSolution(self,processed_input:list, starter_val:int) -> int:
        solution = 0
        id_dict = {}
        for id_num in processed_input:
            if id_num in id_dict.keys():
                id_dict[id_num] += 1
            else:
                id_dict[id_num] = 1
        logging.debug(id_dict)
        sorted_ids = sorted(id_dict, key=id_dict.get)
        #logging.debug(sorted_ids[-3:])
        solution = math.prod(sorted_ids[-3:]) if starter_val == PART1 else math.prod(sorted_ids[:3])
        return solution
    


def main():
    todaySolver = ContextualSolver()
    logging.info(f"Solving Part 1 with starter value {PART1}")
    todaySolver.solve(PART1)
    logging.info(f"Solving Part 2 with starter value {PART2}")
    todaySolver.solve(PART2)
    
if __name__ == "__main__":
    main()