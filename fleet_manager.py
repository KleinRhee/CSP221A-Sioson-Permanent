from abc import ABC, abstractmethod

class Robot(ABC):
    """Abstract base class for all robots."""

    # Class attributes that are shared among all instances
    manufacturer = "Cyberdyne Systems"
    population = 0

    def __init__(self, name, battery = 100):
        self.name = name
        self._battery = battery #internal storage for battery level
        Robot.population += 1 #increment the class attribute population whenever a new robot is created

    @property
    def battery(self):
        """Get the current battery level."""
        return self._battery

    @battery.setter
    def battery(self, value):
        """Set battery with clamping to 0-100."""
        if value < 0:
            self.battery = 0
        elif value > 100:
            self.battery = 100
        else:
            self.battery = value

    def __str__(self):
        """Human-readable string representation."""
        return f"{self.name} ({self.battery}% battery)"

    def __repr__(self):
        """Developer-facing representation."""
        return f"{self.__class__.__name__}(name='{self.name}', battery={self.battery})"

    @abstractmethod
    def perform_task(self):
        """Every subclass must implement this."""
        pass

    def use_battery(self, amount):
        """Shared method that all subclasses use."""
        if amount > self.battery:
            raise InsufficientBatteryError(self.name, amount, self.battery)
        self.battery -= amount