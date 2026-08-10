from abc import ABC, abstractmethod
import logging
import functools

# Setup logging
logging.basicConfig(level=logging.INFO)

# Custom Exception
class InsufficientBatteryError(Exception):
    """Raised when a robot doesn't have enough battery for a task."""
    def __init__(self, name, required, available):
        self.name = name
        self.required = required
        self.available = available
        message = f"{name} needs {required}% battery for this task but only has {available}%."
        super().__init__(message)

# The Robot Base Class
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

    # Alternative Constructor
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

    # Decorator with functools.wraps 
def log_action(func):
    @functools.wraps(func)  # This preserves the function name
    def wrapper(*args, **kwargs):
        logging.info(f"Starting {func.__name__}...")
        result = func(*args, **kwargs)
        logging.info(f"Finished {func.__name__}.")
        return result
    return wrapper

# At Least Two Subclasses
class CleaningRobot(Robot):
    def __init__(self, name, battery=100, dust_capacity=500):
        super().__init__(name, battery) # Let parent handle name/battery
        self.dust_capacity = dust_capacity
        self.dust_collected = 0
        
    @log_action
    def perform_task(self, amount=10):
        # Specific cost for cleaning
        cost = 15
        self.use_battery(cost)
        self.dust_collected = min(self.dust_capacity, self.dust_collected + amount)
        return f"{self.name} vacuumed {amount} dust units."

class DroneRobot(Robot):
    def __init__(self, name, battery=100, max_altitude=1000):
        super().__init__(name, battery)
        self.max_altitude = max_altitude
        
    @log_action
    def perform_task(self, height=100):
        # Specific cost for flying
        cost = 25
        self.use_battery(cost)
        if height > self.max_altitude:
            return f"{self.name} cannot fly that high!"
        return f"{self.name} flew to {height} feet."

    # Fleet Report
def fleet_report(robots):
    print("\n--- Fleet Report ---")
    for bot in robots:
        # Don't care if it's a Drone or Cleaning robot
        print(str(bot)) 
    print("--------------------\n")

# Full try/except/else/finally
def run_task_safely(robot, **kwargs):
    try:
        result = robot.perform_task(**kwargs)
    except InsufficientBatteryError as e:
        # Catch the specific error and log it, preventing a crash
        logging.error(e)
    else:
        # Only runs if NO exception occurred
        print(f"Success: {result}")
    finally:
        # Always runs
        print(f"Final status: {robot.battery}% battery remaining.\n")

        # OOPS I TYPED THIS BY MISTAKE
print(10 / 0)