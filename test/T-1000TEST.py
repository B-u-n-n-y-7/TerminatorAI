from environment.grid import Grid
from agents.john import John
from agents.t1000 import T1000

grid = Grid()

grid.add_obstacle(5,8)
grid.add_obstacle(5,9)
grid.add_obstacle(5,10)
grid.add_obstacle(5,11)

john = John(8,9)
t1000 = T1000(2,9)

for step in range(8):
    print(f"\nStep {step+1}")
    t1000.pursue(john, grid)
    t1000.display_status()