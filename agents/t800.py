from agents.agent import Agent

class T800(Agent):
    def __init__(self, x, y):
        super().__init__("T-800" ,x, y, health=150)

    def protect(self, john, grid):
        possible_moves = [
            (self.x+1, self.y),
            (self.x-1, self.y),
            (self.x, self.y+1),
            (self.x, self.y-1),
        ]
        valid_moves = []

        for x,y in possible_moves:
            if grid.is_valid_position(x, y):
                if (x,y) != (john.x, john.y):
                    distance = abs(x-john.x)+abs(y-john.y)
                    valid_moves.append((distance, x, y))

        if valid_moves:
            best_move = max(valid_moves)
            self.move(best_move[1], best_move[2], grid)
            print("T-800 moving to protect John")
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