from nim_board import NimBoard
from game_definition import NimState, NimAction, NimActionsFunction, NimResultFunction, NimGame
from game_algorithms.interfaces import *
from game_algorithms.game import Game
from agent import Agent, Human, AI

def play(game: Game, initial_state: NimState, agent1: Agent, agent2: Agent):
    """Igramo igru.
    Params:
        game (Game): Igra.
        initial_state (NimState): Inicijalno stanje igre.
        agent1 (Agent): Prvi agent (igrač).
        agent2 (Agent): Drugi agent (igrač).
    """
    current_state = initial_state
    while not game.is_terminal(current_state):
        print(current_state)  # Ispis trenutnog stanja igre
        action = None
        if current_state.player_to_move == agent1.mark:
            action = agent1.make_move(current_state)
        else:
            action = agent2.make_move(current_state)
        current_state = game.result_function.result(current_state, action)
    print(current_state)  # Ispis finalnog stanja igre
    if current_state.state.is_game_over():
        winner = agent1 if current_state.player_to_move == agent2.mark else agent2
        print(f"Pobednik je {winner}!")
    else:
        print("Nerešeno je")

if __name__ == "__main__":
    """ Inicijalizacija svih polja potrebnih za igru, same igre i agenata (igrača)"""
    # Inicijalizacija NimBoard-a sa 3 gomile sa 3, 4 i 5 šibica
    nim_board = NimBoard([3, 4, 5])  # Varirati broj redova i šibica prema potrebi
    #TODO
    #prilikom definisanja inicijalnog stanja, navodi se koji igrač je prvi na potezu (H ili A)

    # Pokretanje igre
    #play(game, initial_state, agent1, agent2)
