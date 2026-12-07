from environment.grid import Grid
from agents.agent import Agent

grid = Grid()
grid.add_obstacle(5,5)

john = Agent("John Connor", 2, 2)

print("Agent Test")
john.display_status()

print("move john")
john.move(3, 2, grid)
john.display_status()

print("Damage test")
john.take_damage(25)
john.display_status()