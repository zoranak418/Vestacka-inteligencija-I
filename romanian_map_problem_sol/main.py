from romanian_map import RomanianMap
from search_algorithms.problem import Problem
from search_algorithms.search import Search
from search_algorithms.bfs import BFS
from search_algorithms.dfs import DFS
from search_algorithms.ucs import UCS
from search_algorithms.gbfs import GBFS
from search_algorithms.a_star import AStar
from problem_definition import RomanianMapState, RomanianMapAction, RomanianMapActionsFunction, RomanianMapResultFunction, RomanianMapGoalTestFunction, RomanianMapStepCostFunction, RomanianMapHeuristicFunction

def solve(algorithm: Search[RomanianMapState, RomanianMapAction]):
    print(f"Pretraga {algorithm.__class__.__name__} algoritmom...")
    total_cost = 0
    state = initial_state
    for action in algorithm.search():
        print(action)
        new_state = result_function.result(state, action)
        total_cost += step_cost_function.cost(state, action, new_state)
        state = new_state
    print(f"Ukupna cena puta: {total_cost}")
    print('-' * 30)

if __name__ == "__main__":
    romanian_map = RomanianMap("straight_line_distances.txt", "city_connections.txt")
    initial_state = RomanianMapState("Arad")
    actions_function = RomanianMapActionsFunction(romanian_map.city_connections)
    result_function = RomanianMapResultFunction()
    goal_test = RomanianMapGoalTestFunction()
    step_cost_function = RomanianMapStepCostFunction(romanian_map.city_connections)
    problem = Problem(initial_state, actions_function, result_function, goal_test, step_cost_function)

    # Neinformisana pretraga
    print("-----------------------Neinformisana pretraga-----------------")
    solve(BFS(problem))
    solve(DFS(problem))
    solve(UCS(problem))
    # Informisana pretraga
    print("-----------------------Informisana pretraga-------------------")
    heuristic_function = RomanianMapHeuristicFunction(romanian_map.straigth_line_distances)
    problem = Problem(initial_state, actions_function, result_function, goal_test, step_cost_function, heuristic_function)
    solve(GBFS(problem))
    solve(AStar(problem))