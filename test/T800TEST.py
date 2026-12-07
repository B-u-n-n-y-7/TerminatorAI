from agents.agent import Agent
from environment.grid import Grid
from agents.john import John
from agents.t800 import T800

grid = Grid()

grid.add_obstacle(5,5)
grid.add_obstacle(5,6)

john = John(10, 10)
t800 = T800(2,2)

print("Before protection")
john.display_status()
t800.display_status()

t800.protect(john, grid)

print("\nAfter protection")
john.display_status()
t800.display_status()