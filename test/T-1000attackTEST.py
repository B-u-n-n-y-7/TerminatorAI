from environment.grid import Grid
from agents.john import John
from agents.t1000 import T1000

grid = Grid()

john = John(5,5)
t1000 = T1000(5,6)

print("Before attack:")
john.display_status()
t1000.display_status()

t1000.attack(john)

print("\nAfter Attack:")
john.display_status()
t1000.display_status()