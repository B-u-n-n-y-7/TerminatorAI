from agents.agent import Agent
from environment.grid import Grid


class Simulation:
    def __init__(self, grid, john, t800, t1000):
        self.grid = grid
        self.john = john
        self.t800 = t800
        self.t1000 = t1000
        self.grid.register_agents(john)
        self.grid.register_agents(t800)
        self.grid.register_agents(t1000)
        self.steps = 0
        self.john_reached_safe_zone = False
        self.initial_health = {
            "John Connor": john.health,
            "T-800": t800.health,
            "T-1000": t1000.health
        }
        self.distane_travelled = {
            "John Connor": 0,
            "T-800": 0,
            "T-1000": 0
        }

    def run_step(self):
        self.steps += 1

        previous_positions = {
            "John Connor": (self.john.x, self.john.y),
            "T-800": (self.t800.x, self.t800.y),
            "T-1000": (self.t1000.x, self.t1000.y)
        }

        print(f"\nSimulation Step{self.steps}.")

        if self.john.is_alive() and self.t1000.is_alive():
            if self.john.health <= 60:
                self.john.move_to_safe_zone(self.grid)
            else:
                self.john.evade(self.t1000.x, self.t1000.y, self.grid)
        if self.t800.is_alive() and self.john.is_alive():
            self.t800.protect(self.john, self.grid)
        if self.t1000.is_alive() and self.john.is_alive():
            self.t1000.pursue(self.john, self.grid)
        if self.t800.is_alive() and self.t1000.is_alive():
            self.t800.defend(self.john, self.t1000)
        if self.t1000.is_alive() and self.john.is_alive():
            self.t1000.attack(self.john)
        for agent in [self.john, self.t800, self.t1000]:
            if (agent.x, agent.y) in self.grid.hazards:
                agent.take_damage(5)
                print(f"{agent.name} stepped on a mine!")

        self.john.display_status()
        self.t800.display_status()
        self.t1000.display_status()

        agents = [self.john, self.t800, self.t1000]
        for agent in agents:
            old_x, old_y = previous_positions[agent.name]
            distance = abs(agent.x - old_x)+abs(agent.y - old_y)
            self.distane_travelled[agent.name] += distance

        if self.grid.safe_zone == (self.john.x, self.john.y):
            self.john_reached_safe_zone = True
            print("\nJohn Connor is safe!")

    def display_results(self):
        print("\nSimulation Results:")
        print(f"Total Steps Survived: {self.steps}")
        print(f"John Connor Final health: {self.john.health}")
        print(f"T800 Final Health: {self.t800.health}")
        print(f"T1000 Final Health: {self.t1000.health}")
        print(f"John Connor Damage: " f"{self.initial_health['John Connor']-self.john.health}")
        print(f"T800 Damage: " f"{self.initial_health['T-800']-self.t800.health}")
        print(f"T1000 Damage: " f"{self.initial_health['T-1000']-self.t1000.health}")
        print(f"John Connor journey: {self.distane_travelled['John Connor']}")
        print(f"T800 journey: {self.distane_travelled['T-800']}")
        print(f"T1000 journey: {self.distane_travelled['T-1000']}")

        if not self.john.is_alive():
            print("\nJohn Connor has been Killed!")
        elif not self.t1000.is_alive():
            print("\nT-1000 is killed!")
        else:
            print("\nSimulation Complete! No Kills!")

    def run(self, max_steps=10):
        print("Simulation...")
        for _ in range(max_steps):
            if not self.john.is_alive():
                print("\nJohn Connor has been Killed!")
                break

            if not self.t1000.is_alive():
                print("\nT-1000 is killed!")
                break

            self.run_step()

            if self.john_reached_safe_zone:
                print("\nJohn Connor made it alive!")
                break

        print("\nSimulation Complete!")
        print(f"Total Steps: {self.steps}")
        self.display_results()
