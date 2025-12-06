# task1_factory/vehicles.py
"""Vehicle base classes and concrete implementations."""

import logging
from abc import ABC, abstractmethod

logger = logging.getLogger(__name__)


class Vehicle(ABC):
    """Abstract base class for vehicles."""

    def __init__(self, make: str, model: str, region_spec: str) -> None:
        """
        Initialize a vehicle.

        Args:
            make: Vehicle manufacturer name
            model: Vehicle model name
            region_spec: Regional specification (e.g., "US Spec" or "EU Spec")
        """
        self.make: str = make
        self.model: str = model
        self.region_spec: str = region_spec

    @abstractmethod
    def start_engine(self) -> None:
        """Start the vehicle engine."""
        pass


class Car(Vehicle):
    """A car vehicle implementation."""

    def start_engine(self) -> None:
        """Start the car engine and log the action."""
        display_name = f"{self.make} {self.model} ({self.region_spec})"
        logger.info(f"{display_name}: Двигун запущено")


class Motorcycle(Vehicle):
    """A motorcycle vehicle implementation."""

    def start_engine(self) -> None:
        """Start the motorcycle engine and log the action."""
        display_name = f"{self.make} {self.model} ({self.region_spec})"
        logger.info(f"{display_name}: Мотор заведено")

