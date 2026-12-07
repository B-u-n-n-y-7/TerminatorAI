from agents.agent import Agent

class T1000(Agent):
    def __init__(self, x, y):
        super().__init__("T-1000", x, y, health=120)

    def pursue(self, john, grid):
        possible_moves = [
            (self.x+1, self.y),
            (self.x-1, self.y),
            (self.x, self.y-1),
            (self.x, self.y+1),
        ]
        valid_moves = []
        for x,y in possible_moves:
            if grid.is_valid_position(x, y):
                if (x,y) != (john.x, john.y):
                    distance = abs(x-john.x)+ abs(y-john.y)
                    valid_moves.append((distance, x, y))

        if valid_moves:
            best_move = min(valid_moves)
            self.move(best_move[1], best_move[2], grid)
            print("T-1000 pursuing John")
        else:
            print("T-1000 can't pursue John")

    def attack(self, john):
        distance = abs(self.x - john.x) + abs(self.y - john.y)

        if distance == 1:
            john.take_damage(20)
            print("T-1000 Attacked John!")
        else:
            print("John far from range!")