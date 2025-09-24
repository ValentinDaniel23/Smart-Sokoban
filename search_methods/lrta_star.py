from .solver import Solver
from .heuristic import Heuristic
import random

class LRTA_Star(Solver):
    def __init__(self, map, seed=42):
        super().__init__(map)
        random.seed(seed)

    def solve(self):
        return self.lrta_star_agent()

    def lrta_star_agent(
            self,
            max_steps=150,
            repeat_limit=5000,
            bad_chain=8
        ):
        start_state = self.map
        heuristic = Heuristic(start_state, 1)
        H = {}
        H[self.simplify_state(start_state)] = heuristic.run(start_state, self.simplify_state(start_state))

        repeat = 0
        ans = None

        while True:
            path = [start_state]
            min_chain = [heuristic.run(start_state, self.simplify_state(start_state))]
            discovered = set([heuristic.run(start_state, self.simplify_state(start_state))])

            done = False
            repeat += 1

            while len(path):
                current_state = path[-1]
                if current_state.is_solved():
                    done = True
                    break

                if len(path) == max_steps + 1:
                    break

                simplified_state = self.simplify_state(current_state)

                if (len(path) >= bad_chain and path[-1] == path[-bad_chain]):
                    path.pop()
                    min_chain.pop()
                    H[simplified_state] = float('inf')
                    discovered.remove(current_state)
                    continue

                next_state = []
                min_cost = float('inf')

                for neighbor in current_state.get_neighbours():
                    simplified_neighbor = self.simplify_state(neighbor)

                    if simplified_neighbor not in H:
                        H[simplified_neighbor] = heuristic.run(neighbor, self.simplify_state(neighbor))

                    if H[simplified_neighbor] == min_cost:
                        next_state.append(neighbor)

                    if H[simplified_neighbor] < min_cost:
                        min_cost = H[simplified_neighbor]
                        next_state.clear()
                        next_state.append(neighbor)


                next = random.choice(next_state)
                simplified_next = self.simplify_state(next)

                if next in discovered:
                    while True:
                        curr_state = path[-1]
                        simplified_curr_state = self.simplify_state(curr_state)

                        min_curr_cost = float('inf')

                        for neighbor in current_state.get_neighbours():
                            simplified_neighbor = self.simplify_state(neighbor)
                            min_curr_cost = min(min_curr_cost, H[simplified_neighbor])

                        path.pop()
                        min_chain.pop()
                        H[simplified_state] = max(H[simplified_state], min_curr_cost + 1)
                        discovered.remove(current_state)

                        if simplified_curr_state == simplified_next:
                            break

                path.append(next)
                min_chain.append(min(min_chain[-1], H[simplified_next]))
                H[simplified_state] = max(H[simplified_state], min_cost + 1)
                discovered.add(next)

            if done and len(path) < max_steps:
                max_steps = len(path)
                repeat = 0
                ans = path

            if ans is not None and repeat >= repeat_limit:
                return ans

            reversed_path = path[::-1]
            reversed_path = reversed_path[1:]

            for state in reversed_path:
                min_cost = float('inf')
                for neighbor in state.get_neighbours():
                    simplified_neighbor = self.simplify_state(neighbor)
                    min_cost = min(min_cost, H[simplified_neighbor])
                simplified_state = self.simplify_state(state)
                H[simplified_state] = max(H[simplified_state], min_cost + 1)

"""
    repeat_limit == 1:

    Summary:
    Test file: easy_map1
    Steps: 73
    Execution time: 0.01 seconds

    Test file: easy_map2
    Steps: 9
    Execution time: 0.00 seconds

    Test file: hard_map1
    Steps: 140
    Execution time: 0.59 seconds

    Test file: hard_map2
    Steps: 51
    Execution time: 0.66 seconds

    Test file: large_map1
    Steps: 85
    Execution time: 0.15 seconds

    Test file: large_map2
    Steps: 148
    Execution time: 9.03 seconds

    Test file: medium_map1
    Steps: 78
    Execution time: 0.10 seconds

    Test file: medium_map2
    Steps: 68
    Execution time: 1.31 seconds

    Test file: super_hard_map1
    Steps: 135
    Execution time: 12.32 seconds



    repeat_limit == 5000:

    Summary:
    Test file: easy_map1
    Steps: 19
    Execution time: 5.09 seconds

    Test file: easy_map2
    Steps: 9
    Execution time: 3.63 seconds

    Test file: hard_map1
    Steps: 31
    Execution time: 18.04 seconds

    Test file: hard_map2
    Steps: 38
    Execution time: 19.61 seconds

    Test file: large_map1
    Steps: 29
    Execution time: 14.91 seconds

    Test file: large_map2
    Steps: 40
    Execution time: 104.71 seconds

    Test file: medium_map1
    Steps: 21
    Execution time: 10.50 seconds

    Test file: medium_map2
    Steps: 32
    Execution time: 19.33 seconds

    Test file: super_hard_map1
    Steps: 53
    Execution time: 191.39 seconds
"""