class Grid:
    def __init__(self, width=20, height=20):
        self.width = width
        self.height = height
        self.obstacles = []

    def add_obstacle(self, x, y):
        if self.is_valid_position(x,y):
            self.obstacles.append((x,y))

    def is_valid_position(self, x, y):
        return 0<= x < self.width and 0<= y < self.height and (x, y) not in self.obstacles

    def display(self):
        for y in range(self.height):
            row = ""
            for x in range(self.width):
                if (x,y) in self.obstacles:
                    row += "# "
                else:
                    row += "."
            print(row)