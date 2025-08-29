class Car:
    def __init__(self, model, engine, horsepower, top_speed):
        self.model = model
        self.engine = engine
        self.horsepower = horsepower
        self.top_speed = top_speed
        self.features = []

    def add_feature(self, feature):
        self.features.append(feature)
        return f"Added feature: {feature}"

    def get_specs(self):
        specs = f"""
{self.model} Specifications:
Engine: {self.engine}
Horsepower: {self.horsepower} hp
Top Speed: {self.top_speed} mph"""
        if self.features:
            specs += "\nFeatures:"
            for feature in self.features:
                specs += f"\n- {feature}"
        return specs


class AstonMartin(Car):
    def __init__(self, model, engine, horsepower, top_speed, luxury_package):
        super().__init__(model, engine, horsepower, top_speed)
        self.luxury_package = luxury_package

    def get_specs(self):
        return super().get_specs() + f"\nLuxury Package: {self.luxury_package}"


class CyberTruck(Car):
    def __init__(self, model, engine, horsepower, top_speed, towing_capacity):
        super().__init__(model, engine, horsepower, top_speed)
        self.towing_capacity = towing_capacity

    def get_specs(self):
        return super().get_specs() + f"\nTowing Capacity: {self.towing_capacity} lbs"


class JeepWrangler(Car):
    def __init__(self, model, engine, horsepower, top_speed, terrain_mode):
        super().__init__(model, engine, horsepower, top_speed)
        self.terrain_mode = terrain_mode

    def get_specs(self):
        return super().get_specs() + f"\nTerrain Mode: {self.terrain_mode}"


# Example usage
if __name__ == "__main__":
    # Create an Aston Martin
    aston = AstonMartin("DB11", "5.2L V12 Twin-Turbo", 630, 208, "Premium Plus")
    aston.add_feature("Hand-stitched leather interior")
    aston.add_feature("Carbon fiber accents")
    print(aston.get_specs())

    print("\n" + "="*50 + "\n")

    # Create a Cybertruck
    cybertruck = CyberTruck("Cybertruck", "Tri-Motor Electric", 845, 130, 14000)
    cybertruck.add_feature("Bulletproof exterior")
    cybertruck.add_feature("Adaptive air suspension")
    print(cybertruck.get_specs())

    print("\n" + "="*50 + "\n")

    # Create a Jeep Wrangler
    jeep = JeepWrangler("Wrangler Rubicon", "3.6L V6", 285, 112, "Rock-Crawling")
    jeep.add_feature("Removable doors and roof")
    jeep.add_feature("Heavy-duty axles")
    print(jeep.get_specs())
