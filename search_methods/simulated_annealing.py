from .solver import Solver
from .heuristic import Heuristic
from sokoban.map import BOX_SYMBOL
import numpy as np
import random
from collections import deque

class SimulatedAnnealing(Solver):
    def __init__(self, map, seed=42):
        self.map = map
        random.seed(seed)
        np.random.seed(seed)

    def solve(self):
        return self.simulated_annealing_agent()

    def in_bounds(self, x, y):
        return 0 <= x < self.map.length and 0 <= y < self.map.width

    def equivalent_states(self, map):
        # BFS to find equivalent states
        # Two states are equivalent if they have the same box positions and the same target positions
        states = deque([map])
        discovered = {self.simplify_state(map): None}
        equivalent = []

        while True and states:
            current_state = states.popleft()
            simplified_state = self.simplify_state(current_state)

            for neighbor in current_state.get_neighbours():
                simplified_neighbor = self.simplify_state(neighbor)

                if simplified_state[1] != simplified_neighbor[1]:
                    continue

                if simplified_neighbor not in discovered:
                    discovered[simplified_neighbor] = None
                    states.append(neighbor)

            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nx, ny = simplified_state[0][0] + dx, simplified_state[0][1] + dy
                if self.in_bounds(nx, ny) and current_state.map[nx][ny] == BOX_SYMBOL:
                    equivalent.append(current_state)
                    break

        return equivalent

    def restore_states(self, map, end_state):
        # BFS to restore the path from the end state to the start state
        states = deque([map])
        discovered = {self.simplify_state(map): None}
        path = []
        simplified_start_state = self.simplify_state(map)
        simplified_end_state = self.simplify_state(end_state)

        if simplified_start_state == simplified_end_state:
            return []

        while True and states:
            current_state = states.popleft()
            simplified_state = self.simplify_state(current_state)

            for neighbor in current_state.get_neighbours():
                simplified_neighbor = self.simplify_state(neighbor)

                if simplified_neighbor not in discovered:
                    discovered[simplified_neighbor] = current_state
                    states.append(neighbor)

                if simplified_neighbor == simplified_end_state:
                    current_state = neighbor
                    simplified_state = simplified_neighbor
                    while simplified_state != simplified_start_state:
                        path.append(current_state)
                        current_state = discovered[simplified_state]
                        simplified_state = self.simplify_state(current_state)
                    return path[::-1]

                if simplified_state[1] != simplified_neighbor[1]:
                    continue

        return path

    def softmax(self, x):
        e_x = np.exp(x - np.max(x))
        return e_x / e_x.sum()

    def simulated_annealing_agent(
            self,
            t_init: float = 900.,
            t_final: float = 1.,
            cooling: float = 0.9,
            alpha: float = 0.02,
            bad_chain: int = 6,
            repeated_chain: int = 3,
            repeat_steps: int = 10
        ):

        start_state = self.map
        equivalent_states = self.equivalent_states(start_state)

        heuristic = Heuristic(start_state, 2)
        h = {}
        remembered_states = {}
        discovered = set()
        path = [start_state]
        chain = [equivalent_states[0]]
        returned = [0]
        min_chain = [heuristic.run(chain[-1], self.simplify_state(chain[-1]))]

        state_nr = 0
        t = t_init

        while t > t_final and chain:
            current_state = chain[-1]
            if current_state.is_solved():
                break

            simplified_state = self.simplify_state(current_state)
            equivalent_states = self.equivalent_states(current_state)
            if simplified_state not in remembered_states:
                for equivalent_state in equivalent_states:
                    remembered_states[self.simplify_state(equivalent_state)] = state_nr
                h[state_nr] = heuristic.run(current_state, simplified_state)
                state_nr += 1

            current_state_nr = remembered_states[simplified_state]
            discovered.add(current_state_nr)
            returned[-1] += 1

            if (len(chain) > bad_chain and min_chain[-1] == min_chain[-bad_chain]) or returned[-1] == repeated_chain:
                chain.pop()
                returned.pop()
                min_chain.pop()

                discovered.remove(current_state_nr)
                h[current_state_nr] = float("inf")
                t /= cooling
                continue

            neighbors = []
            for equivalent_state in equivalent_states:
                for neighbor in equivalent_state.get_neighbours():
                    simplified_neighbor = self.simplify_state(neighbor)
                    if simplified_state[1] != simplified_neighbor[1]:
                        if simplified_neighbor in remembered_states:
                            neighbor_nr = remembered_states[simplified_neighbor]

                            if neighbor_nr not in discovered and h[neighbor_nr] != float("inf"):
                                neighbors.append(neighbor)
                        elif heuristic.run(neighbor, simplified_neighbor) != float("inf"):
                            neighbors.append(neighbor)

            if not neighbors:
                chain.pop()
                returned.pop()
                min_chain.pop()

                discovered.remove(current_state_nr)
                h[current_state_nr] = float("inf")
                t /= cooling
                continue

            scores = np.array([heuristic.run(neighbor, self.simplify_state(neighbor)) for neighbor in neighbors])
            probabilities = self.softmax(-scores)
            found = False

            for i in range (repeat_steps):
                chosen_index = np.random.choice(len(neighbors), p=probabilities)
                next_state = neighbors[chosen_index]

                delta = heuristic.run(current_state, self.simplify_state(current_state)) - heuristic.run(next_state, self.simplify_state(next_state))

                if delta > 0:
                    found = True
                else:
                    if random.random() < np.exp(delta / (t * alpha)):
                        found = True
                if found:
                    break

            if found == True:
                chain.append(next_state)
                returned.append(0)
                min_chain.append(min(min_chain[-1], heuristic.run(next_state, self.simplify_state(next_state))))
                t *= cooling
            else:
                chain.pop()
                returned.pop()
                min_chain.pop()
                discovered.remove(current_state_nr)
                h[current_state_nr] = float("inf")
                t /= cooling

        for state in chain:
            path.extend(self.restore_states(path[-1], state))

        return path

"""
    Summary:
    Test file: easy_map1
    Steps: 19
    Execution time: 0.01 seconds

    Test file: easy_map2
    Steps: 11
    Execution time: 0.01 seconds

    Test file: hard_map1
    Steps: 44
    Execution time: 0.10 seconds

    Test file: hard_map2
    Steps: 39
    Execution time: 0.03 seconds

    Test file: large_map1
    Steps: 49
    Execution time: 1.03 seconds

    Test file: large_map2
    Steps: 134
    Execution time: 2.84 seconds

    Test file: medium_map1
    Steps: 42
    Execution time: 0.23 seconds

    Test file: medium_map2
    Steps: 77
    Execution time: 0.54 seconds

    Test file: super_hard_map1
    Steps: 82
    Execution time: 0.81 seconds
"""