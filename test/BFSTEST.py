from environment.grid import Grid

grid = Grid()

grid.add_obstacle(3,2)
grid.add_obstacle(3,3)
grid.add_obstacle(3,4)

path = grid.find_path((2,3),(5,3))

print("Path Found", path)