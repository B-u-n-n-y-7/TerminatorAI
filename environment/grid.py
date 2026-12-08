from collections import deque

class Grid:
    def __init__(self, width=20, height=20):
        self.width = width
        self.height = height
        self.obstacles = []
        self.safe_zone = None
        self.hazards = []

    def add_obstacle(self, x, y):
        if self.is_valid_position(x,y):
            self.obstacles.append((x,y))

    def add_hazard(self, x, y):
        if self.is_valid_position(x,y):
            self.hazards.append((x,y))

    def is_valid_position(self, x, y):
        return 0<= x < self.width and 0<= y < self.height and (x, y) not in self.obstacles

    def display(self):
        for y in range(self.height):
            row = ""
            for x in range(self.width):
                if (x,y) in self.obstacles:
                    row += "# "
                elif (x,y) in self.hazards:
                    row +="H "
                elif (x, y) == self.safe_zone:
                    row +="S "
                else:
                    row += "."
            print(row)

    def find_path(self,start,goal):
        queue = deque([[start]])
        visited = {start}

        while queue:
            path = queue.popleft()
            current = path[-1]

            if current == goal:
                return path
            x, y = current
            neighbors = [
                (x+1, y),
                (x-1, y),
                (x, y+1),
                (x, y-1),
            ]
            for neighbour in neighbors:
                if neighbour not in visited and self.is_valid_position(*neighbour):
                    visited.add(neighbour)
                    new_path = path + [neighbour]
                    queue.append(new_path)
        return None

    def set_safe_zone(self, x,y):
        if self.is_valid_position(x,y):
            self.safe_zone = (x,y)
            return True
        return False