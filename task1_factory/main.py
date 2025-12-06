# task1_factory/main.py
"""Demo script for the vehicle factory pattern."""

import logging

from task1_factory.factories import EUVehicleFactory, USVehicleFactory

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s - %(name)s - %(message)s",
)


def main() -> None:
    """Demonstrate vehicle factory pattern with US and EU specifications."""
    us_factory = USVehicleFactory()
    eu_factory = EUVehicleFactory()

    # Create US vehicles
    us_car = us_factory.create_car("Toyota", "Corolla")
    us_motorcycle = us_factory.create_motorcycle("Harley-Davidson", "Sportster")

    # Create EU vehicles
    eu_car = eu_factory.create_car("Volkswagen", "Golf")
    eu_motorcycle = eu_factory.create_motorcycle("BMW", "R1200GS")

    # Start engines
    us_car.start_engine()
    us_motorcycle.start_engine()
    eu_car.start_engine()
    eu_motorcycle.start_engine()


if __name__ == "__main__":
    main()

