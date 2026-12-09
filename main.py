from environment.grid import Grid
from agents.john import John
from agents.t800 import T800
from agents.t1000 import T1000
from simulation.engine import Simulation

grid = Grid()

obstacles = [
    (5,5),
    (5,6),
    (5,7),
    (8,8),
    (8,9),
    (8,10),
    (8,11),
]

for x,y in obstacles:
    grid.add_obstacle(x,y)

grid.add_hazard(9,9)
grid.add_hazard(10,8)
grid.set_safe_zone(18,18)
john = John(7,10)
t800 = T800(10,9)
t1000 = T1000(10,11)

print("TERMINATOR!")
grid.display()

simulation = Simulation(grid, john, t800, t1000)

simulation.run(max_steps=60)