from agents.agent import Agent


class Simulation:
    def __init__(self, grid, john, t800, t1000):
        self.grid = grid
        self.john = john
        self.t800 = t800
        self.t1000 = t1000
        self.steps = 0
        self.initial_health = {
            "John Connor": john.health,
            "T-800": t800.health,
            "T-1000": t1000.health
        }

    def run_step(self):
        self.steps += 1

        print(f"\nSimulation Step{self.steps}.")

        if self.john.is_alive() and self.t1000.is_alive():
            self.john.evade(self.t1000.x, self.t1000.y, self.grid)
        if self.t800.is_alive() and self.john.is_alive():
            self.t800.protect(self.john, self.grid)
        if self.t1000.is_alive() and self.john.is_alive():
            self.t1000.pursue(self.john, self.grid)
        if self.t800.is_alive() and self.t1000.is_alive():
            self.t800.defend(self.john, self.t1000)
        if self.t1000.is_alive() and self.john.is_alive():
            self.t1000.attack(self.john)

        self.john.display_status()
        self.t800.display_status()
        self.t1000.display_status()

    def display_results(self):
        print("\nSimulation Results:")
        print(f"Total Steps Survived: {self.steps}")
        print(f"John Connor Final health: {self.john.health}")
        print(f"T800 Final Health: {self.t800.health}")
        print(f"T1000 Final Health: {self.t1000.health}")
        print(f"John Connor Damage: " f"{self.initial_health['John Connor']-self.john.health}")
        print(f"T800 Damage: " f"{self.initial_health['T-800']-self.t800.health}")
        print(f"T1000 Damage: " f"{self.initial_health['T-1000']-self.t1000.health}")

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

        print("\nSimulation Complete!")
        print(f"Total Steps: {self.steps}")
        self.display_results()
