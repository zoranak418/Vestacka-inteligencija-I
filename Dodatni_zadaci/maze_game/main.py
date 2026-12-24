from problem_definition import *
from search_algorithms.problem import * 
from search_algorithms.gbfs import *
from search_algorithms.astar import *

def solve(initial_state, problem, algorithm):
    print(f"Pretraga {algorithm.__class__.__name__} algoritmom...")
    state = initial_state
    if not algorithm.search():
        print(f"Nema rešenja. Broj istraženih stanja: {algorithm.num_visited}")
        return
    for action in algorithm.search():
        print(f"{state} -> h={problem.heuristic_function.h(state)}")
        print(action)
        state = problem.result_function.result(state, action)
    print(state)
    print(f"Broj istraženih stanja: {algorithm.num_visited}")

def print_maze(maze):
    for row in maze:
        for f in row:
            print(f, end=' ')
        print()

if __name__ == "__main__":
    # Definicija lavirinta (0 = slobodno, 1 = zid)
    maze = [
        [0, 1, 0, 0, 0],
        [0, 1, 0, 1, 0],
        [0, 0, 0, 1, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 0, 0, 0]
    ]
    
    # Početna i ciljna pozicija 
    start = (0, 0)
    goal = (4, 4)
    
    # Zamke sa dodatnim troškovima
    traps = {
        (2, 2): 5,  # Pozicija (2, 2) ima trošak 5
        (3, 4): 3   # Pozicija (3, 4) ima trošak 3
    }

    print_maze(maze)
    
    # Inicijalizacija problema
    #TODO
    
    
    # Rešavanje problema GBFS algoritmom
    #TODO

    print("--------------------------------------------------")

    # Rešavanje problema A* algoritmom
    #TODO

