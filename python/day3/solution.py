#!/usr/bin/python3
import logging
import sys
from io import IOBase
#import re 
import math
#from dataclasses import dataclass
from pprint import pprint

from itertools import groupby


TESTING_STATE = False
SUBMIT = True
logging_level = logging.DEBUG if TESTING_STATE else logging.INFO
logging.basicConfig(level=logging_level)
PART1 = 1
PART2 = 2
P1_SOLUTION = [1,1,1,1,2,2,2,2,5,30]
P2_SOLUTION = [1,1,1,1,6,6,5,196]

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
        lines = [line.strip() for line in input_file.readlines()]
        separator = "?"
        processed = [list(group) for is_sep, group in groupby(lines, lambda x: x == separator) if not is_sep]
        #logging.debug(processed)
        return processed # will be passed as first argument to workSolution

    def testInput(self,solution:int,starter_val:int) -> bool:
            if starter_val == PART1:
                return solution == P1_SOLUTION # expected result of part 1 test
            return solution == P2_SOLUTION # expected result of part 2 test
    
    def workSolution(self,processed_input:list, starter_val:int) -> list:
        solution = []
        for forest_map in processed_input:
            #logging.debug("NEW MAP")
            #logging.debug("\n"+"\n".join(forest_map))
            squares = self.checkMap(forest_map)
            logging.debug(f"Found {squares} squares")
            solution.append(squares)
        return solution

    def checkMap(self,forest_map:list) -> int:
        num_sq = 0
        lenX,lenY = len(forest_map[0]),len(forest_map)
        treeMap = self.findTrees(forest_map)
        #num_sq = self.checkMapHelper(treeMap,0,lenX,lenY)
        for y in range(lenY-1):
            #logging.debug(f"checking y {y}")
            for x in treeMap[y]:
                y_compare = min(y + x,lenY-1)
                while y_compare >= y:
                    for x_compare in treeMap[y_compare][::-1]:
                        if x_compare <= x:
                            break
                        x3,y3,x4,y4 = self.findOtherSquarePoints(x,y,x_compare,y_compare)
                        if x3 >= 0 and x4 >= 0 and y3 < lenY and y4 < lenY: #validate in range
                            if x3 in treeMap[y3] and x4 in treeMap[y4]:
                                logging.debug(f"Found a square at ({x},{y}),({x_compare},{y_compare}),({x3},{y3}),({x4},{y4})")
                                num_sq += 1
                    y_compare -= 1
        return num_sq

    def findTrees(self,forest_map:list) -> list:
        treeMap = [[] for i in range(len(forest_map))]
        for y in range(len(forest_map)):
            for x in range(len(forest_map[0])):
                if forest_map[y][x] == '#':
                    treeMap[y].append(x)
        logging.debug(treeMap)
        return treeMap

    def checkMapHelper(self,treeMap:list,start_idx:int,lenX:int,lenY:int) -> int:
        num_sq = 0
        if start_idx == lenX or start_idx == lenY:
            return num_sq
        
        
        num_sq += self.checkMapHelper(treeMap,start_idx+1,lenX,lenY)
        return num_sq

    def findOtherSquarePoints(self,x1:int,y1:int,x2:int,y2:int) -> tuple:
        x_delta = x2-x1
        y_delta = y2-y1
        x3 = x1 - y_delta
        y3 = y1 + x_delta
        x4 = x2 - y_delta
        y4 = y2 + x_delta
        return (x3,y3,x4,y4)
    
    def checkMapHelperOld(self,forest_map:list,start_idx:int,lenX:int,lenY:int) -> int:
        num_sq = 0
        if start_idx == lenX or start_idx == lenY:
            return num_sq
        inc = 1
        while forest_map[start_idx][start_idx]=='#' and start_idx+inc < lenX and start_idx+inc < lenY:
            if forest_map[start_idx][start_idx+inc]=='#' and forest_map[start_idx+inc][start_idx]=='#':
                if forest_map[start_idx+inc][start_idx+inc]=='#':
                    logging.debug(f"Found a square at ({start_idx},{start_idx}),({start_idx},{start_idx+inc}),({start_idx+inc},{start_idx}),({start_idx+inc},{start_idx+inc})")
                    num_sq += 1
            inc += 1
        newX_idx, inc = start_idx+1, 1
        while newX_idx < lenX: 
            while  forest_map[start_idx][newX_idx]=='#' and newX_idx+inc < lenX and start_idx+inc < lenY:
                #logging.debug(f"Checking from {start_idx},{newX_idx}")
                if forest_map[start_idx][newX_idx+inc]=='#' and forest_map[start_idx+inc][newX_idx]=='#':
                    if forest_map[start_idx+inc][newX_idx+inc]=='#':
                        logging.debug(f"Found a square at ({start_idx},{newX_idx}),({start_idx},{newX_idx+inc}),({start_idx+inc},{newX_idx}),({start_idx+inc},{newX_idx+inc})")
                        num_sq += 1
                inc += 1
            newX_idx += 1
            inc = 1
        newY_idx, inc = start_idx+1, 1
        while newY_idx < lenY: 
            while forest_map[newY_idx][start_idx]=='#' and start_idx+inc < lenX and newY_idx+inc < lenY:
                #logging.debug(f"Checking from {newY_idx},{start_idx}")
                if forest_map[newY_idx][start_idx+inc]=='#' and forest_map[newY_idx+inc][start_idx]=='#':
                    if forest_map[newY_idx+inc][start_idx+inc]=='#':
                        logging.debug(f"Found a square at ({newY_idx},{start_idx}),({newY_idx},{start_idx+inc}),({newY_idx+inc},{start_idx}),({newY_idx+inc},{start_idx+inc})")
                        num_sq += 1
                inc += 1
            newY_idx += 1
            inc = 1
        num_sq += self.checkMapHelper(forest_map,start_idx+1,lenX,lenY)
        return num_sq

    
    



def main():
    todaySolver = ContextualSolver()
    #logging.info(f"Solving Part 1 with starter value {PART1}")
    #todaySolver.solve(PART1)
    logging.info(f"Solving Part 2 with starter value {PART2}")
    todaySolver.solve(PART2)
    
if __name__ == "__main__":
    main()