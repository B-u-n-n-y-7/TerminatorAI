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
            if grid.is_valid_position(x, y):
                distance = abs(x-threat_x)+abs(y-threat_y)
                valid_moves.append((distance, x, y))

        if valid_moves:
            best_move = max(valid_moves)
            self.move(best_move[1], best_move[2], grid)
            print("John is escaping threat!")

    def move_to_safe_zone(self, grid):
        if grid.safe_zone is None:
            print("No Safe zone available!")
            return

        path = grid.find_path((self.x, self.y), grid.safe_zone)
        if path is not None and len(path) > 1:
            next_position = path[1]
            self.move(next_position[0], next_position[1], grid)
            print("John is running to safe zone!")