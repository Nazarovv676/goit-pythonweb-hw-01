# task1_factory/factories.py
"""Factory classes for creating vehicles with regional specifications."""

from abc import ABC, abstractmethod

from task1_factory.vehicles import Car, Motorcycle, Vehicle


class VehicleFactory(ABC):
    """Abstract factory for creating vehicles with regional specifications."""

    @abstractmethod
    def create_car(self, make: str, model: str) -> Vehicle:
        """
        Create a car with regional specifications.

        Args:
            make: Car manufacturer name
            model: Car model name

        Returns:
            A Car instance with appropriate regional specifications
        """
        pass

    @abstractmethod
    def create_motorcycle(self, make: str, model: str) -> Vehicle:
        """
        Create a motorcycle with regional specifications.

        Args:
            make: Motorcycle manufacturer name
            model: Motorcycle model name

        Returns:
            A Motorcycle instance with appropriate regional specifications
        """
        pass


class USVehicleFactory(VehicleFactory):
    """Factory for creating US specification vehicles."""

    def create_car(self, make: str, model: str) -> Vehicle:
        """
        Create a car with US specifications.

        Args:
            make: Car manufacturer name
            model: Car model name

        Returns:
            A Car instance with US specifications
        """
        return Car(make=make, model=model, region_spec="US Spec")

    def create_motorcycle(self, make: str, model: str) -> Vehicle:
        """
        Create a motorcycle with US specifications.

        Args:
            make: Motorcycle manufacturer name
            model: Motorcycle model name

        Returns:
            A Motorcycle instance with US specifications
        """
        return Motorcycle(make=make, model=model, region_spec="US Spec")


class EUVehicleFactory(VehicleFactory):
    """Factory for creating EU specification vehicles."""

    def create_car(self, make: str, model: str) -> Vehicle:
        """
        Create a car with EU specifications.

        Args:
            make: Car manufacturer name
            model: Car model name

        Returns:
            A Car instance with EU specifications
        """
        return Car(make=make, model=model, region_spec="EU Spec")

    def create_motorcycle(self, make: str, model: str) -> Vehicle:
        """
        Create a motorcycle with EU specifications.

        Args:
            make: Motorcycle manufacturer name
            model: Motorcycle model name

        Returns:
            A Motorcycle instance with EU specifications
        """
        return Motorcycle(make=make, model=model, region_spec="EU Spec")

