import logging
import functools
from abc import ABC, abstractmethod

# Configure basic logging level
logging.basicConfig(level=logging.INFO)


# -------------------------------------------------------------------
# 1.4 Custom Exception
# Handles specific cases where task battery requirements are not met.
# -------------------------------------------------------------------
class InsufficientBatteryError(Exception):
    def __init__(self, name, required, available):
        self.name = name
        self.required = required
        self.available = available
        message = f"{name} needs {required}% battery for this task but only has {available}%."
        super().__init__(message)


# -------------------------------------------------------------------
# 1.1 & 1.7 Robot Base Class
# Abstract base class enforcing the interface for all robot models.
# -------------------------------------------------------------------
class Robot(ABC):
    manufacturer = "Cyberdyne"  
    population = 0              
    
    def __init__(self, name, battery=100):
        self.name = name
        self.battery = battery  
        Robot.population += 1   
        
    @property
    def battery(self):
        return self._battery
        
    @battery.setter
    def battery(self, value):
        if value < 0:
            self._battery = 0
        elif value > 100:
            self._battery = 100
        else:
            self._battery = value

    def use_battery(self, amount):
        if amount > self.battery:
            raise InsufficientBatteryError(self.name, amount, self.battery)
        self.battery -= amount

    @classmethod
    def from_config(cls, config):
        return cls(config["name"], config.get("battery", 100))
        
    def __str__(self):
        return f"{self.name} ({self.battery}% battery)"
        
    def __repr__(self):
        return f"{self.__class__.__name__}(name={self.name!r}, battery={self.battery!r})"
        
    @abstractmethod
    def perform_task(self, **kwargs):
        pass


# -------------------------------------------------------------------
# 1.6 Decorator
# Wraps target methods to log execution start and end times.
# -------------------------------------------------------------------
def log_action(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logging.info(f"Starting {func.__name__}...")
        result = func(*args, **kwargs)
        logging.info(f"Finished {func.__name__}.")
        return result
    return wrapper


# -------------------------------------------------------------------
# 1.2 Robot Subclasses
# Concrete implementations of the Robot base class.
# -------------------------------------------------------------------
class CleaningRobot(Robot):
    def __init__(self, name, battery=100, dust_capacity=500):
        super().__init__(name, battery) 
        self.dust_capacity = dust_capacity
        self.dust_collected = 0
        
    @log_action
    def perform_task(self, amount=10):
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
        cost = 25
        self.use_battery(cost)
        if height > self.max_altitude:
            return f"{self.name} cannot fly that high!"
        return f"{self.name} flew to {height} feet."


# -------------------------------------------------------------------
# 1.3 Fleet Management Operations
# Demonstrates polymorphism by operating on base class interface.
# -------------------------------------------------------------------
def fleet_report(robots):
    print("\n--- Fleet Report ---")
    for bot in robots:
        print(str(bot)) 
    print("--------------------\n")


# -------------------------------------------------------------------
# 1.5 Exception Handling
# Safe wrapper for task execution using complete try/except structure.
# -------------------------------------------------------------------
def run_task_safely(robot, **kwargs):
    try:
        result = robot.perform_task(**kwargs)
    except InsufficientBatteryError as e:
        logging.error(e)
    else:
        print(f"Success: {result}")
    finally:
        print(f"Final status: {robot.battery}% battery remaining.\n")


# -------------------------------------------------------------------
# 1.8 Mutable Class Attribute Trap Demonstration
# Proof of concept separating shared reference state from instance state.
# -------------------------------------------------------------------
class BuggyRobot:
    logs = []  

    def add_log(self, entry):
        self.logs.append(entry)

class FixedRobot:
    def __init__(self):
        self.logs = []  


# -------------------------------------------------------------------
# Main Execution Block
# -------------------------------------------------------------------
if __name__ == "__main__":
    print("--- 1.8 Mutable Trap Demo ---")
    b1, b2 = BuggyRobot(), BuggyRobot()
    b1.add_log("B1 booted up")
    print(f"Buggy sharing: b2 sees b1's logs -> {b2.logs}")
    
    config = {"name": "Aqua-Drone", "battery": 15}
    drone = DroneRobot.from_config(config)
    roomba = CleaningRobot("Roomba", battery=100)
    fleet = [roomba, drone]
    
    fleet_report(fleet)
    
    print("--- Running Roomba Task ---")
    run_task_safely(roomba, amount=20)
    
    print("--- Running Drone Task (Will Fail) ---")
    run_task_safely(drone, height=500)
    
    print("--- Functools Wraps Check ---")
    print(f"Method name is preserved: {roomba.perform_task.__name__}")