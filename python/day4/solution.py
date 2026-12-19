#!/usr/bin/python3
import logging
import sys
from io import IOBase
#import re 
import math
#from dataclasses import dataclass
from pprint import pprint

TESTING_STATE = True
SUBMIT = False
logging_level = logging.DEBUG if TESTING_STATE else logging.INFO
logging.basicConfig(level=logging_level)
PART1 = 1
PART2 = 2
P1_SOLUTION = 16
P2_SOLUTION = 16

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
        solution = 0
        alphabet = "roygbv"
        if starter_val == 2:
            processed_input = ["".join(processed_input)]
        for barcode in processed_input:
            logging.debug(f"Checking {barcode}...")
            if len(set(barcode)) == 1:
                solution += 1
            elif len(set(barcode)) == 2 and '?' in barcode:
                solution += 1
            else:
                sub_bc = barcode.strip('?')
                if '?' not in sub_bc:
                    if len(sub_bc) == len(set(sub_bc)): #stripped, no betwixt WCs, no repeating chars
                        #logging.debug(f"No wildcards, no repeating chars in sub-barcode {sub_bc}")
                        solution += len(sub_bc)
                    # if no wildcards, check for repeating sub-patterns
                    else:
                        #logging.debug(f"No wildcards in sub-barcode {sub_bc}")
                        pattern_len = len(set(sub_bc))
                        min_pattern = sub_bc[:pattern_len]
                        #logging.debug(f"First min pattern to check: {min_pattern}")
                        while sub_bc not in min_pattern * (int(len(sub_bc)/pattern_len) + 1):
                            pattern_len += 1
                            min_pattern = sub_bc[:pattern_len]
                            #logging.debug(f"\tnow checking sub-pattern: {min_pattern}")
                        solution += pattern_len

                # if wildcards, ??
                else:
                    logging.debug(f"Wildcards in sub-barcode {sub_bc}")
                    charmap = {}
                    for char in set(sub_bc):
                        charmap[char] = [i for i, ch in enumerate(sub_bc) if ch == char]
                    logging.debug(f"Charmap: {charmap}")
                    pattern_len = len(set(sub_bc))-2
                    found_pattern = False
                    while not found_pattern:
                        found_pattern = True
                        pattern_len += 1
                        if pattern_len > len(sub_bc):
                            logging.debug(f"Failure case. no match found")
                            break
                        logging.debug(f"Checking pattern length {pattern_len}")
                        for char in [c for c in set(sub_bc) if c in alphabet]:
                            if not found_pattern:
                                break
                            for idx in charmap[char]:
                                if not found_pattern:
                                    break
                                temp = idx + pattern_len
                                while temp < len(sub_bc):
                                    if not found_pattern:
                                        break
                                    if temp not in charmap['?'] and temp not in charmap[char]:
                                        found_pattern = False
                                    temp += pattern_len
                        
                    logging.debug(f"Found pattern of length {pattern_len}")
                    solution += pattern_len
                        

        return solution
    
    



def main():
    todaySolver = ContextualSolver()
    #logging.info(f"Solving Part 1 with starter value {PART1}")
    #todaySolver.solve(PART1)
    logging.info(f"Solving Part 2 with starter value {PART2}")
    todaySolver.solve(PART2)
    
if __name__ == "__main__":
    main()