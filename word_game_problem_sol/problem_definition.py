from search_algorithms.interfaces import State, Action, ActionsFunction, ResultFunction, GoalTestFunction, StepCostFunction, HeuristicFunction

class WordState(State):
    def __init__(self, word: str):
        self.word = word

    def __str__(self) -> str:
        return f"Trenutna reč: {self.word}"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, type(self)):
            return NotImplemented
        return self.word == other.word
    
    def __hash__(self) -> int:
        return hash(self.word)
    
class WordAction(Action):
    def __init__(self, i: int, j: int):
        self.i = i
        self.j = j

    def __str__(self) -> str:
        return f"Zamena pozicija {self.i} i {self.j}"
    
class WordActionsFunction(ActionsFunction[WordState, WordAction]):
    def actions(self, state: WordState):
       return [WordAction(i, j) for i in range(len(state.word)) for j in range(i + 1, len(state.word))]
    
class WordResultFunction(ResultFunction[WordState, WordAction]):
    def result(self, state: WordState, action: WordAction):
        i, j = action.i, action.j
        letters: list[str] = list(state.word)
        letters[i], letters[j] = letters[j], letters[i]
        return WordState(''.join(letters))
    
class WordGoalTestFunction(GoalTestFunction[WordState]):
    def __init__(self, goal_word: str):
        self.goal_word = goal_word

    def is_goal_state(self, state: WordState) -> bool:
        return state.word == self.goal_word
    
class WordStepCostFunction(StepCostFunction[WordState, WordAction]):
    def cost(self, state: WordState, action: WordAction, state1: WordState) -> float:
       return 1
    
class WordHeuristicFunction(HeuristicFunction[WordState]):
    def __init__(self, goal_word: str):
        self.goal_word = goal_word

    def h(self, state: WordState) -> float:
        assert len(state.word) == len(self.goal_word)
        wrong_pos = 0
        for i in range(len(state.word)):
            if state.word[i] != self.goal_word[i]:
                wrong_pos += 1
        #return wrong_pos - nećemo ovako, jer onda heuristička funkcija ne bi bila dopustiva
        return wrong_pos / 2.0
