#!/usr/bin/python3
import logging
import sys
from io import IOBase
#import re 
import math
#from dataclasses import dataclass
from pprint import pprint
from collections import deque



TESTING_STATE = True
SUBMIT = True
logging_level = logging.DEBUG if TESTING_STATE else logging.INFO
logging.basicConfig(level=logging_level)
PART1 = 1
PART2 = 2
P1_SOLUTION = 6
P2_SOLUTION = (12,22)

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
        processed = list(map(str.strip,input_file.readlines()))
        return processed # will be passed as first argument to workSolution

    def testInput(self,solution:int,starter_val:int) -> bool:
            if starter_val == PART1:
                return solution == P1_SOLUTION # expected result of part 1 test
            return solution == P2_SOLUTION # expected result of part 2 test
    
    def workSolution(self,processed_input:list, starter_val:int) -> int:
        solution = 0
        grid = self.findCompleteGrid(processed_input)
        sq_side = math.sqrt(len(grid))
        center_idx = int(sq_side)//2
        logging.debug(f"Square side: {sq_side}, center coord: ({center_idx},{center_idx})")
        coords = self.findCoords(grid)
        #logging.debug(f"coords: {coords}")
        center = next((k for k, v in coords.items() if v == (center_idx,center_idx)), None)
        one_coord = (47,30) if SUBMIT else (11,20)
        transformation = self.findOrientation(coords)
        one_transformed = transformation(*coords['1'])
        dx = one_coord[0] - one_transformed[0]
        dy = one_coord[1] - one_transformed[1]
        target = '2026' if SUBMIT else '7'
        target_coord = transformation(*coords[target])
        solution = int(center) if starter_val == 1 else (target_coord[0]+dx,target_coord[1]+dy)
        return solution

    def findCompleteGrid(self,instructs:list) -> dict:
        finalGrid = {}
        for inst in instructs:
            idn,connects = inst.split('-')[0],inst.split('-')[1].split(',')
            if idn not in finalGrid:
                finalGrid[idn] = connects
            elif not all([x in finalGrid[idn] for x in connects]):
                finalGrid[idn] = list(set(finalGrid[idn] + connects))
            for conn in connects:
                if conn not in finalGrid:
                    finalGrid[conn] = [idn]
                elif idn not in finalGrid[conn]:
                    finalGrid[conn].append(idn)
        return finalGrid

    def trimCorners(self,grid:dict) -> dict:
        corners = {k:v for k,v in grid.items() if len(v) == 2}
        while len(corners) > 0:
            for k,v in corners.items():
                for point in v:
                    grid[point].remove(k)
                    if grid[point] == []:
                        logging.debug(f"point {point} connections is now empty after removing {k}. Corners array is size {len(corners)}")
                grid.__delitem__(k)
            dangles = {k:v for k,v in grid.items() if len(v) == 1}
            for k,v in dangles.items():
                for point in v:
                    grid[point].remove(k)
                    if grid[point] == []:
                        logging.debug(f"point {point} connections is now empty after removing {k}. Corners array is size {len(corners)}")
                grid.__delitem__(k)
            corners = {k:v for k,v in grid.items() if len(v) == 2}
            #logging.debug(f"New corners: {corners}")
        return grid

    def findCoords(self,grid:dict) -> dict:
        coords = {}
        corners = {k:v for k,v in grid.items() if len(v) == 2}
        start_corner = list(corners.keys())[0]
        coords[start_corner] = (0,0)
        [a,b] = grid[start_corner]
        coords[a] = (0,1)
        coords[b] = (1,0)
        insx = [x for x in grid[a] if x in grid[b]]
        coords[insx[0]] = (1,1)
        logging.debug(f"starting coord square: {coords}")
        queue = deque()
        for p in list(set(grid[a] + grid[b])):
            if p not in coords:
                queue.append(p)
        while len(queue) > 0:
            point = queue.popleft()
            conns = grid[point]
            anchors = []
            for c in sorted(conns,key=lambda x: len(grid[x])):
                if c not in coords:
                    if c not in queue:
                        queue.append(c)
                else:
                    anchors.append(c)
            if len(anchors) == 1:
                edge = coords[anchors[0]]
                if edge[0] == 0:
                    coords[point] = (0,edge[1]+1)
                else:
                    coords[point] = (edge[0]+1,0)
            elif len(anchors) == 2:
                edge1 = coords[anchors[0]]
                edge2 = coords[anchors[1]]
                coords[point] = (max(edge1[0],edge2[0]),max(edge1[1],edge2[1]))
            else:
                logging.error(f"[ERR] UNK state point: {point}, conns: {conns}, anchors: {anchors}")
            logging.debug(f"done with point {point}")

        
        return coords

    def findOrientation(self,coords:dict):
        one_coord = (47,30) if SUBMIT else (11,20)
        two_coord = (29,59) if SUBMIT else (10,22)
        three_coord = (56,35) if SUBMIT else (12,20)
        p1 = coords['1']
        p2 = coords['2']
        p3 = coords['3']
        true_v12 = (two_coord[0]-one_coord[0],two_coord[1]-one_coord[1])
        true_v13 = (three_coord[0]-one_coord[0],three_coord[1]-one_coord[1])
        v12 = (p2[0]-p1[0],p2[1]-p1[1])
        v13 = (p3[0]-p1[0],p3[1]-p1[1])
        def passthru(x,y):
            return (x,y)
        def reflected(x,y):
            return (y,x)
        def rotate_90(x,y):
            return (-y,x)
        def rotate_90_reflected(x,y):
            return reflected(*rotate_90(x,y))
        def rotate_180(x,y):
            return (-x,-y)
        def rotate_180_reflected(x,y):
            return reflected(*rotate_180(x,y))
        def rotate_270(x,y):
            return (y,-x)
        def rotate_270_reflected(x,y):
            return reflected(*rotate_270(x,y))

        # test each rotation, reflection against the true vectors
        if true_v12 == v12 and true_v13 == v13: # no change:
            return passthru
        elif true_v12 == reflected(*v12) and true_v13 == reflected(*v13):
            return reflected
        elif true_v12 == rotate_90(*v12) and true_v13 == rotate_90(*v13):
            return rotate_90
        elif true_v12 == rotate_90_reflected(*v12) and true_v13 == rotate_90_reflected(*v13):
            return rotate_90_reflected
        elif true_v12 == rotate_180(*v12) and true_v13 == rotate_180(*v13):
            return rotate_180
        elif true_v12 == rotate_180_reflected(*v12) and true_v13 == rotate_180_reflected(*v13):
            return rotate_180_reflected
        elif true_v12 == rotate_270(*v12) and true_v13 == rotate_270(*v13):
            return rotate_270
        elif true_v12 == rotate_270_reflected(*v12) and true_v13 == rotate_270_reflected(*v13):
            return rotate_270_reflected
        else:
            logging.error(f"No valid transformation found")
            return None




def main():
    todaySolver = ContextualSolver()
    logging.info(f"Solving Part 1 with starter value {PART1}")
    todaySolver.solve(PART1)
    logging.info(f"Solving Part 2 with starter value {PART2}")
    todaySolver.solve(PART2)
    
if __name__ == "__main__":
    main()