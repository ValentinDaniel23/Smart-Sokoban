from sokoban.moves import *
from sokoban.map import *
from collections import deque
import itertools

class Heuristic:
    def __init__(self, map, type):
        self.map = map
        self.distances = {}
        self.directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        for x in range(map.length):
            for y in range(map.width):
                self.distances[(x, y)] = self.bfs_distance((x, y))
        self.type = type

    def in_bounds(self, x, y):
        return 0 <= x < self.map.length and 0 <= y < self.map.width

    def bfs_distance(self, start):
        # BFS to calculate distances from start position to all other positions
        queue = deque([(start, 0)])
        visited = set([start])
        distances = [[float('inf')] * self.map.width for _ in range(self.map.length)]
        distances[start[0]][start[1]] = 0

        while queue:
            (x, y), dist = queue.popleft()

            for dx, dy in self.directions:
                nx, ny = x + dx, y + dy
                if self.in_bounds(nx, ny) and (nx, ny) not in visited:
                    if self.map.map[nx][ny] != OBSTACLE_SYMBOL:
                        visited.add((nx, ny))
                        distances[nx][ny] = dist + 1
                        queue.append(((nx, ny), dist + 1))

        return distances

    def find_unfitted(self):
        self.unfitted_boxes = [
            box for box in self.boxes
            if box not in self.targets
        ]

    def closest_boxes_product_cost(self):
        min_cost = float('inf')
        for target in itertools.permutations(self.targets):
            total_cost = 1
            for box_pos, target_pos in zip(self.boxes, target):
                total_cost *= (self.distances[box_pos][target_pos[0]][target_pos[1]] + 1)
            min_cost = min(min_cost, total_cost)

        return min_cost

    def closest_boxes_fitting_cost(self):
        min_cost = float('inf')
        for target in itertools.permutations(self.targets):
            total_cost = 0
            for box_pos, target_pos in zip(self.boxes, target):
                total_cost += self.distances[box_pos][target_pos[0]][target_pos[1]]
            min_cost = min(min_cost, total_cost)

        return min_cost

    def player_to_box_cost(self, compare):
        if self.unfitted_boxes:
            return compare(
                self.distances[self.player][box[0]][box[1]] - 1 for box in self.unfitted_boxes
            )
        else:
            return 0

    def deadlocked_map(self):
        # Check if the map is deadlocked
        # A box is deadlocked if it is surrounded by walls or other boxes
        non_blocked = deque()
        map_non_blocked = set()

        for box in self.boxes:
            ok = True
            for i in range (4):
                n1 = (box[0] + self.directions[i][0], box[1] + self.directions[i][1])
                n2 = (box[0] + self.directions[(i + 1) % 4][0], box[1] + self.directions[(i + 1) % 4][1])

                if not (self.in_bounds(n1[0], n1[1]) and self.map.map[n1[0]][n1[1]] != OBSTACLE_SYMBOL and self.map.map[n1[0]][n1[1]] != BOX_SYMBOL) and \
                   not (self.in_bounds(n2[0], n2[1]) and self.map.map[n2[0]][n2[1]] != OBSTACLE_SYMBOL and self.map.map[n2[0]][n2[1]] != BOX_SYMBOL):
                    ok = False
                    break
            if ok == True:
                non_blocked.append(box)
                map_non_blocked.add(box)

        while non_blocked:
            box = non_blocked.popleft()

            for i in range(4):
                n = (box[0] + self.directions[i][0], box[1] + self.directions[i][1])
                if self.in_bounds(n[0], n[1]) and self.map.map[n[0]][n[1]] == BOX_SYMBOL and n not in map_non_blocked:
                    ok = True
                    for j in range(4):
                        n1 = (n[0] + self.directions[j][0], n[1] + self.directions[j][1])
                        n2 = (n[0] + self.directions[(j + 1) % 4][0], n[1] + self.directions[(j + 1) % 4][1])

                        if not (self.in_bounds(n1[0], n1[1]) and self.map.map[n1[0]][n1[1]] != OBSTACLE_SYMBOL and (self.map.map[n1[0]][n1[1]] != BOX_SYMBOL or n1 in map_non_blocked)) and \
                           not (self.in_bounds(n2[0], n2[1]) and self.map.map[n2[0]][n2[1]] != OBSTACLE_SYMBOL and (self.map.map[n2[0]][n2[1]] != BOX_SYMBOL or n2 in map_non_blocked)):
                            ok = False
                            break
                    if ok == True:
                        non_blocked.append(n)
                        map_non_blocked.add(n)

        for box in self.boxes:
            if box not in map_non_blocked and box not in self.targets:
                return False
        return True

    def run(self, map, simplified):
        self.map = map
        self.targets = map.targets
        self.player = simplified[0]
        self.boxes = list(simplified[1])

        if not self.deadlocked_map():
            return float('inf')

        self.find_unfitted()

        if self.type == 1:
            return self.closest_boxes_fitting_cost() + \
                   self.player_to_box_cost(min)
        return self.closest_boxes_product_cost()