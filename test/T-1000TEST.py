from environment.grid import Grid
from agents.john import John
from agents.t1000 import T1000

grid = Grid()

grid.add_obstacle(5,5)
grid.add_obstacle(5,6)

john = John(10,10)
t1000 = T1000(2,2)

print("Before pursuit:")
john.display_status()
t1000.display_status()

t1000.pursue(john, grid)

print("\nAfter pursuit:")
john.display_status()
t1000.display_status()