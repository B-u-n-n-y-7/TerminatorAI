class Agent:
    def __init__(self, name, x, y, health=100):
        self.name = name
        self.x = x
        self.y = y
        self.health = health

    def move(self, new_x, new_y, grid):
        if grid.can_move_to(new_x, new_y, self):
            self.x = new_x
            self.y = new_y
            return True
        return False

    def take_damage(self, damage):
        self.health -= damage

        if self.health < 0:
            self.health = 0

    def is_alive(self):
        return self.health > 0

    def display_status(self):
        print(f"{self.name}: Position ({self.x}, {self.y})," f"Health: {self.health}")