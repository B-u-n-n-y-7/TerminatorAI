from environment.grid import Grid

grid = Grid()

grid.add_obstacle(5,5)
grid.add_obstacle(6,5)
grid.add_obstacle(7,5)
grid.set_safe_zone(18,18)

print ("Grid Test")
grid.display()