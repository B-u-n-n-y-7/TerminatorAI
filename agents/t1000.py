from agents.agent import Agent

class T1000(Agent):
    def __init__(self, x, y):
        super().__init__("T-1000", x, y, health=120)

    def pursue(self, john, grid):
        possible_targets = [
            (john.x+1, john.y),
            (john.x-1, john.y),
            (john.x, john.y-1),
            (john.x, john.y+1),
        ]
        safe_paths = []
        fallback_paths = []

        for target in possible_targets:
            if grid.is_valid_position(*target):
                safe_path = grid.find_path((self.x, self.y), target, moving_agent=self,avoid_hazards=True)
                if safe_path is not None:
                    safe_paths.append(safe_path)
                else:
                    fallback_path = grid.find_path((self.x, self.y),target,moving_agent=self)
                    if fallback_path is not None:
                        fallback_paths.append(fallback_path)

        paths = safe_paths if safe_paths else fallback_paths

        if paths:
            best_path = min(paths, key=len)
            if len(best_path) > 1:
                next_position = best_path[1]
                self.move(next_position[0], next_position[1], grid)
            print("T1000 Pursuing John!")
        else:
            print("T1000 can't find route to John!")

    def attack(self, john):
        distance = abs(self.x - john.x) + abs(self.y - john.y)

        if distance == 1:
            john.take_damage(20)
            print("T-1000 Attacked John!")
        else:
            print("John far from range!")