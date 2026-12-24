from problem_definition import WordState, WordAction, WordActionsFunction, WordResultFunction, WordGoalTestFunction, WordStepCostFunction, WordHeuristicFunction
from search_algorithms.problem import Problem
from search_algorithms.search import Search
from search_algorithms.gbfs import GBFS
from search_algorithms.astar import AStar

def solve(initial_state: WordState, problem: Problem[WordState, WordAction], algorithm: Search[WordState, WordAction]):
    print(f"Pretraga {algorithm.__class__.__name__} algoritmom...")
    state = initial_state
    if len(initial_state.word) != len(problem.goal_test_function.goal_word):
        print("Inicijalna i ciljna reč moraju biti iste dužine.")
        return 
    actionList = algorithm.search()
    print("-" * 30)
    if not actionList:
        print(f"Nema rešenja. Broj istraženih stanja: {algorithm.num_visited}")
        return
    for action in actionList:
        print(f"{state} -> h={problem.heuristic_function.h(state)}")
        print(action)
        state = problem.result_function.result(state, action)
    print(state)
    print(f"Broj istraženih stanja: {algorithm.num_visited}")

if __name__ == "__main__":
    initial_word = input("Inicijalna reč: ")
    goal_word = input("Ciljna reč: ")
    initial_state = WordState(initial_word)
    actions_function = WordActionsFunction()
    result_function = WordResultFunction()
    goal_test_function = WordGoalTestFunction(goal_word)
    step_cost_function = WordStepCostFunction()
    heuristic_function = WordHeuristicFunction(goal_word)
    problem = Problem(initial_state=initial_state, 
                      actions_function=actions_function,
                      result_function=result_function,
                      goal_test_function=goal_test_function,
                      step_cost_function=step_cost_function,
                      heuristic_function=heuristic_function)
    gbfs = GBFS(problem)
    solve(initial_state, problem, gbfs)
    print("--------------------------------------------------")
    astar = AStar(problem)
    solve(initial_state, problem, astar)