from abc import ABC, abstractmethod
from typing import Generic, List

from .problem import Problem
from .interfaces import A, S
from .node import Node

class Search(ABC, Generic[S, A]):
    """Klasa definiše algoritme neinformisane pretrage"""

    def __init__(self, problem: Problem[S, A]):
        """Inicijalizacija algoritma neinformisane pretrage
        Params:
            problem (Problem): Problem.
        """
        assert isinstance(problem, Problem), "problem mora biti instanca klase Problem"
        self.problem = problem

    @abstractmethod
    def search(self) -> List[A]:
        """Traži rešenje problema.
        Povratna vrednost:
            List[Action]: Lista akcija potrebnih da bi se došlo do cilja.
        """
        pass

    def solution(self, goal_node: Node) -> List[A]:
        """Vraća sve akcije koje agent treba da izvede da bi došao do cilja.
        Params:
            goal_node (Node): Ciljni čvor iz pretrage grafa.
        Povratna vrednost:
            List[Action]: Lista akcija potrebnih da bi se došlo do cilja.
        """
        actions: list[A] = []
        node = goal_node
        while node.parent_node is not None:
            if node.action is not None:
                actions.append(node.action)
            node = node.parent_node
        actions.reverse()
        return actions
      