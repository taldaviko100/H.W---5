class Body:
    def __init__(self, mass, heat_capacity, temperature):
        self.mass = mass
        self.heat_capacity = heat_capacity
        self.temperature = temperature

    def add_heat(self, heat):
        temperature_change = heat / (self.mass * self.heat_capacity)
        self.temperature = self.temperature + temperature_change
        return self.temperature


if __name__ == "__main__":
    body = Body(100, 0.15, 200)

    print(body.add_heat(20))
    print(body.add_heat(-40))