from typing import List
import heapq

from .search import Search
from .interfaces import Action
from .node import AStarNode

class AStar(Search):
    """Rešavanje problema A zvezda algoritmom."""

    def __init__(self, problem):
        assert problem.is_informed, "Problem mora biti informisane pretrage."
        #TODO          
        pass

    def search(self) -> List[Action]:
        #TODO
        return None