from typing import List
import heapq

from .search import Search
from .interfaces import Action
from .node import GBFSNode

class GBFS(Search):
    """Rešavanje problema GBFS algoritmom."""

    def __init__(self, problem):
        assert problem.is_informed, "Problem mora biti informisane pretrage."     
        #TODO          
        pass

    def search(self) -> List[Action]:
        #TODO
        return None