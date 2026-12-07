from environment.grid import Grid
from agents.john import John

grid = Grid()

grid.add_obstacle(5,5)
grid.add_obstacle(5,6)
grid.add_obstacle(5,7)

john = John(2,2)

print("before threat:")
john.display_status()

threat_x = 3
threat_y = 2

john.evade(threat_x, threat_y, grid)

print("\nafter threat:")
john.display_status()