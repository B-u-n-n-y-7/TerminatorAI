from agents.agent import Agent
from environment.grid import Grid
from agents.john import John
from agents.t800 import T800

grid = Grid()

grid.add_obstacle(5,8)
grid.add_obstacle(5,9)
grid.add_obstacle(5,10)
grid.add_obstacle(5,11)

john = John(8, 9)
t800 = T800(2,9)

for step in range(9):
    print(f"\nStep {step+1}")
    t800.protect(john, grid)
    t800.display_status()

print("Before protection")
john.display_status()
t800.display_status()

t800.protect(john, grid)

print("\nAfter protection")
john.display_status()
t800.display_status()