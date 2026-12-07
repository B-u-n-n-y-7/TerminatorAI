from environment.grid import Grid
from agents.john import John
from agents.t800 import T800
from agents.t1000 import T1000

grid = Grid()

john = John(5,5)
t800 = T800(5,6)
t1000 = T1000(5,7)

print("Before defence:")
john.display_status()
t800.display_status()
t1000.display_status()

t800.defend(john, t1000)

print("\nAfter defence:")
john.display_status()
t800.display_status()
t1000.display_status()