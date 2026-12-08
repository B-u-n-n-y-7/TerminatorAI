from environment.grid import Grid
from agents.john import John
from agents.t800 import T800
from agents.t1000 import T1000
from simulation.engine import Simulation

grid = Grid(width=20, height=20)

grid.add_obstacle(5,5)
grid.add_obstacle(5,6)
grid.add_obstacle(5,7)
grid.add_obstacle(8,8)
grid.add_obstacle(8,9)
grid.add_obstacle(8,11)
grid.set_safe_zone(18,18)

john = John(10,10)
t800 = T800(10,9)
t1000 = T1000(10,11)

john.health = 100

simulation = Simulation(grid, john, t800, t1000)

simulation.run(max_steps=20)