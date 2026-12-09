from agents.agent import Agent

class John(Agent):
    def __init__(self, x, y):
        super().__init__("John Connor", x, y, health=100)

    def evade(self, threat_x, threat_y, grid):
        possible_moves = [
            (self.x+1, self.y),
            (self.x-1, self.y),
            (self.x, self.y+1),
            (self.x, self.y-1),
        ]
        valid_moves = []
        for x,y in possible_moves:
            if grid.can_move_to(x, y, self):
                distance = abs(x-threat_x)+abs(y-threat_y)
                next_moves = [
                    (x+1, y),
                    (x-1, y),
                    (x, y+1),
                    (x, y-1),
                ]
                mobility = sum(1 for nx,ny in next_moves if grid.is_valid_position(nx, ny) and not grid.is_occupied(nx, ny, self))
                hazard_penalty = 10 if (x,y) in grid.hazards else 0
                score = distance + mobility - hazard_penalty
                valid_moves.append((score, x,y))

        if valid_moves:
            best_move = max(valid_moves)
            self.move(best_move[1], best_move[2], grid)
            print("John is escaping threat!")
        else:
            print("John can't find safe move!")

    def move_to_safe_zone(self, grid):
        if grid.safe_zone is None:
            print("No Safe zone available!")
            return

        path = grid.find_path((self.x, self.y), grid.safe_zone, moving_agent=self, avoid_hazards=True)

        if path is None:
            path = grid.find_path((self.x, self.y), grid.safe_zone, moving_agent=self)

        if path is not None and len(path) > 1:
            next_position = path[1]
            self.move(next_position[0], next_position[1], grid)
            print("John is running to safe zone!")
        else:
            print("John can't find safe zone!")