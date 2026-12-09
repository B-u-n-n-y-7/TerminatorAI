from agents.agent import Agent

class T800(Agent):
    def __init__(self, x, y):
        super().__init__("T-800" ,x, y, health=150)

    def protect(self, john, grid):
        possible_targets = [
            (john.x+1, john.y),
            (john.x-1, john.y),
            (john.x, john.y+1),
            (john.x, john.y-1),
        ]
        safe_paths = []
        fallback_paths = []

        for target in possible_targets:
            if grid.is_valid_position(*target):
                safe_path = grid.find_path((self.x, self.y), target, moving_agent=self, avoid_hazards=True)
                if safe_path is not None:
                    safe_paths.append(safe_path)
                else:
                    fallback_path = grid.find_path((self.x, self.y), target, moving_agent=self)
                    if fallback_path is not None:
                        fallback_paths.append(fallback_path)

        paths = safe_paths if safe_paths else fallback_paths

        if paths:
            best_path = min(paths, key=len)

            if len(best_path) > 1:
                next_position = best_path[1]
                self.move(next_position[0], next_position[1], grid)
            print("T800 Protecting John")

        else:
            print("T-800 can't move any closer")

    def defend(self, john, t1000):
        john_distance = abs(self.x - john.x) + abs(self.y - john.y)
        enemy_distance = abs(self.x - t1000.x) + abs(self.y - t1000.y)

        if john_distance <= 1 and enemy_distance <=1:
            t1000.take_damage(25)
            print("T-800 Attacked T1000!")
            print("T-1000 health down 25!")
        else:
            print("T-1000 far from range!")