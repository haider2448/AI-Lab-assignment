import random


class Environment:
    def __init__(self):
        self.rooms = {
            "A": random.randint(0, 2),
            "B": random.randint(0, 2),
            "C": random.randint(0, 2),
            "D": random.randint(0, 2)
        }

        self.location = random.choice(list(self.rooms.keys()))


class VacuumCleaner:
    def __init__(self, environment):
        self.environment = environment

        self.cleaned_rooms = 0
        self.light_cleaned = 0
        self.heavy_cleaned = 0
        self.movements = 0
        self.power_used = 0
        self.score = 0

    def get_percept(self):
        return self.environment.rooms[self.environment.location]

    def choose_action(self):
        dust = self.get_percept()

        if dust == 2:
            return "DEEP CLEAN"
        elif dust == 1:
            return "CLEAN"
        else:
            return "MOVE"

    def clean_room(self, dust):
        room = self.environment.location

        if dust == 2:
            print(f"Room {room} has heavy dust.")
            print("Action: Deep Cleaning")

            self.environment.rooms[room] = 0
            self.heavy_cleaned += 1
            self.cleaned_rooms += 1
            self.power_used += 3
            self.score += 15

        else:
            print(f"Room {room} has light dust.")
            print("Action: Cleaning")

            self.environment.rooms[room] = 0
            self.light_cleaned += 1
            self.cleaned_rooms += 1
            self.power_used += 1
            self.score += 10

    def move(self):
        rooms = list(self.environment.rooms.keys())
        current = rooms.index(self.environment.location)
        next_room = (current + 1) % len(rooms)

        old_room = self.environment.location
        self.environment.location = rooms[next_room]

        self.movements += 1
        self.power_used += 1
        self.score -= 1

        print(f"Moving from Room {old_room} to Room {self.environment.location}")

    def all_clean(self):
        return all(dust == 0 for dust in self.environment.rooms.values())

    def run(self):
        step = 1

        while not self.all_clean():
            print(f"\nStep {step}")
            print(f"Room {self.environment.location}: {condition_name(self.get_percept())}")

            action = self.choose_action()

            if action == "MOVE":
                self.move()
            else:
                self.clean_room(self.get_percept())

            step += 1


def condition_name(dust):
    return {0: "Clean", 1: "Light Dust", 2: "Heavy Dust"}[dust]


def show_environment(environment):
    for room, dust in environment.rooms.items():
        print(f"Room {room}: {condition_name(dust)}")


def main():
    environment = Environment()
    agent = VacuumCleaner(environment)

    print("VACUUM CLEANER")
    print("-" * 30)

    print("\nInitial Environment")
    show_environment(environment)

    print(f"\nStarting Room: {environment.location}")

    agent.run()

    print("\nFinal Environment")
    print("-" * 30)
    show_environment(environment)

    print("\nPerformance Report")
    print("-" * 30)
    print(f"Rooms Cleaned       : {agent.cleaned_rooms}")
    print(f"Light Dust Cleaned  : {agent.light_cleaned}")
    print(f"Heavy Dust Cleaned  : {agent.heavy_cleaned}")
    print(f"Movements           : {agent.movements}")
    print(f"Power Used          : {agent.power_used}")
    print(f"Performance Score   : {agent.score}")

    print("\nAll rooms are clean.")


if __name__ == "__main__":
    main()
