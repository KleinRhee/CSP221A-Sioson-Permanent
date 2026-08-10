from abc import ABC, abstractmethod
import logging
import functools

# Setup logging
logging.basicConfig(level=logging.INFO)

# 1.4 Custom Exception
class InsufficientBatteryError(Exception):
    """Raised when a robot doesn't have enough battery for a task."""
    def __init__(self, name, required, available):
        self.name = name
        self.required = required
        self.available = available
        message = f"{name} needs {required}% battery for this task but only has {available}%."
        super().__init__(message)

# 1.1 The Robot Base Class
class Robot(ABC):
    manufacturer = "Cyberdyne"  # Class attribute shared by all robots
    population = 0              # Plain number, increases on creation
    
    def __init__(self, name, battery=100):
        self.name = name
        self.battery = battery  # This triggers the @property setter below
        Robot.population += 1   # Modify the class attribute directly
        
    # @property controls attribute access
    @property
    def battery(self):
        return self._battery
        
    @battery.setter
    def battery(self, value):
        # Clamping logic to keep battery between 0 and 100
        if value < 0:
            self._battery = 0
        elif value > 100:
            self._battery = 100
        else:
            self._battery = value

    def use_battery(self, amount):
        if amount > self.battery:
            # Polymorphism and Exceptions combined
            raise InsufficientBatteryError(self.name, amount, self.battery)
        self.battery -= amount

    # 1.7 Alternative Constructor (Week 2, Chapter 3.2)
    @classmethod
    def from_config(cls, config):
        # Uses dictionary .get() safely (Week 1, Chapter 5.4)
        return cls(config["name"], config.get("battery", 100))
        
    def __str__(self):
        return f"{self.name} ({self.battery}% battery)"
        
    def __repr__(self):
        return f"{self.__class__.__name__}(name={self.name!r}, battery={self.battery!r})"
        
    @abstractmethod
    def perform_task(self, **kwargs):
        """Every subclass MUST implement this."""
        pass