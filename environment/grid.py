from collections import deque




class Grid:
    def __init__(self, width=20, height=20):
        self.width = width
        self.height = height
        self.obstacles = []
        self.safe_zone = None
        self.hazards = []
        self.agents = []

    def add_obstacle(self, x, y):
        if self.is_valid_position(x,y) and (x,y) not in self.hazards:
            if (x, y) not in self.obstacles:
                self.obstacles.append((x,y))

    def add_hazard(self, x, y):
        if self.is_valid_position(x,y):
            if (x, y) not in self.hazards:
                self.hazards.append((x,y))
                return True
        return False

    def is_valid_position(self, x, y):
        return 0<= x < self.width and 0<= y < self.height and (x, y) not in self.obstacles

    def register_agents(self, agent):
        position = (agent.x, agent.y)

        if not self.is_valid_position(*position):
            raise ValueError(f"{agent.name} Can't Start here!")
        if self.is_occupied(*position):
            raise ValueError(f"{agent.name} Agent on Agent!")
        self.agents.append(agent)

    def is_occupied(self, x, y, moving_agent = None):
        for agent in self.agents:
            if agent is moving_agent:
                continue
            if agent.is_alive() and (agent.x, agent.y) == (x, y):
                return True
        return False

    def can_move_to(self, x, y, agent):
        return self.is_valid_position(x, y) and not self.is_occupied(x,y,agent)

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

    def find_path(self,start,goal, moving_agent = None, avoid_hazards=False):
        if not self.is_valid_position(*goal):
            return None
        if self.is_occupied(*goal, moving_agent):
            return None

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
                nx, ny = neighbour
                if neighbour in visited:
                    continue
                if not self.is_valid_position(nx, ny):
                    continue
                if self.is_occupied(nx, ny, moving_agent):
                    continue
                if avoid_hazards and neighbour in self.hazards:
                    continue

                visited.add(neighbour)
                queue.append(path + [neighbour])
        return None

    def set_safe_zone(self, x,y):
        if self.is_valid_position(x,y) and (x,y) not in self.hazards:
            self.safe_zone = (x,y)
            return True
        return False