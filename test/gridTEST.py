from environment.grid import Grid

grid = Grid()

grid.add_obstacle(5,5)
grid.add_obstacle(6,5)
grid.add_obstacle(7,5)

print ("Grid Test")
grid.display()