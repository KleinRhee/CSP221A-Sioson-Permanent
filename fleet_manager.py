import logging
from abc import ABC, abstractmethod
import functools

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

class InsufficientBatteryError(Exception):
    """Raised when a robot doesn't have enough battery for a task."""
    def __init__(self, name, required, available):
        message = f"{name} needs {required}% battery for this task but only has {available}%."
        super().__init__(message) # Passes the message to the parent Exception class
        self.name = name
        self.required = required
        self.available = available

class Robot(ABC):
    manufacturer = "Cyberdyne Systems" 
    population = 0 

    def __init__(self, name, battery=100):
        self.name = name
        self._battery = 0 
        self.battery = battery
        Robot.population += 1

    @property
    def battery(self):
        return self._battery

    @battery.setter
    def battery(self, value):
        self._battery = max(0, min(100, value))

    def __str__(self):
        return f"{self.name} ({self.battery}% battery)"

    def __repr__(self):
        return f"{self.__class__.__name__}(name='{self.name}', battery={self.battery})"

    @classmethod
    def from_config(cls, config):
        return cls(name=config.get("name"), battery=config.get("battery", 100))

    def use_battery(self, amount):
        if self.battery < amount:
            # We raise our custom exception if the battery is too low
            raise InsufficientBatteryError(self.name, amount, self.battery)
        self.battery -= amount

    @abstractmethod
    def perform_task(self):
        pass

class BuggyRobot:
    tasks = []

    def __init__(self, name):
        self.name = name

class FixedRobot:
    def __init__(self, name):
        self.tasks = [] 