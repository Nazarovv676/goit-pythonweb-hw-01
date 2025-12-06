# task1_factory/tests/test_factory.py
"""Tests for vehicle factory pattern."""

import logging

import pytest

from task1_factory.factories import EUVehicleFactory, USVehicleFactory
from task1_factory.vehicles import Car, Motorcycle, Vehicle


def test_us_factory_creates_vehicle_instances() -> None:
    """Test that US factory creates instances of Vehicle type."""
    factory = USVehicleFactory()
    car = factory.create_car("Toyota", "Corolla")
    motorcycle = factory.create_motorcycle("Harley-Davidson", "Sportster")

    assert isinstance(car, Vehicle)
    assert isinstance(motorcycle, Vehicle)
    assert isinstance(car, Car)
    assert isinstance(motorcycle, Motorcycle)


def test_eu_factory_creates_vehicle_instances() -> None:
    """Test that EU factory creates instances of Vehicle type."""
    factory = EUVehicleFactory()
    car = factory.create_car("Volkswagen", "Golf")
    motorcycle = factory.create_motorcycle("BMW", "R1200GS")

    assert isinstance(car, Vehicle)
    assert isinstance(motorcycle, Vehicle)
    assert isinstance(car, Car)
    assert isinstance(motorcycle, Motorcycle)


def test_us_factory_sets_region_spec() -> None:
    """Test that US factory sets region_spec correctly."""
    factory = USVehicleFactory()
    car = factory.create_car("Toyota", "Corolla")
    motorcycle = factory.create_motorcycle("Harley-Davidson", "Sportster")

    assert car.region_spec == "US Spec"
    assert motorcycle.region_spec == "US Spec"


def test_eu_factory_sets_region_spec() -> None:
    """Test that EU factory sets region_spec correctly."""
    factory = EUVehicleFactory()
    car = factory.create_car("Volkswagen", "Golf")
    motorcycle = factory.create_motorcycle("BMW", "R1200GS")

    assert car.region_spec == "EU Spec"
    assert motorcycle.region_spec == "EU Spec"


def test_car_start_engine_logs_message(caplog: pytest.LogCaptureFixture) -> None:
    """Test that car start_engine logs expected message."""
    with caplog.at_level(logging.INFO):
        factory = USVehicleFactory()
        car = factory.create_car("Toyota", "Corolla")
        car.start_engine()

    assert "Toyota Corolla (US Spec): Двигун запущено" in caplog.text


def test_motorcycle_start_engine_logs_message(caplog: pytest.LogCaptureFixture) -> None:
    """Test that motorcycle start_engine logs expected message."""
    with caplog.at_level(logging.INFO):
        factory = EUVehicleFactory()
        motorcycle = factory.create_motorcycle("Harley-Davidson", "Sportster")
        motorcycle.start_engine()

    assert "Harley-Davidson Sportster (EU Spec): Мотор заведено" in caplog.text

