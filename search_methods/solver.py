from sokoban.map import Map

class Solver:

    def __init__(self, map: Map):
        self.map = map

    def simplify_state(self, state):
        player_pos = (state.player.x, state.player.y)
        box_positions = tuple(sorted((box.x, box.y) for box in state.boxes.values()))
        return (player_pos, box_positions)

    def solve(self):
        raise NotImplementedError
