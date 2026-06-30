"""
Unit 1.2: Intelligent Agents - Concepts & Types
This script demonstrates a Simple Reflex Agent and a Model-Based Reflex Agent.
"""

# Example 1: Simple Reflex Agent (Thermostat)
# A simple reflex agent only acts on current percepts, ignoring history.
class SimpleReflexThermostat:
    def __init__(self, desired_temp):
        self.desired_temp = desired_temp
        
    def act(self, current_temp):
        if current_temp < self.desired_temp:
            return "TURN_ON_HEATER"
        elif current_temp > self.desired_temp:
            return "TURN_ON_AC"
        else:
            return "DO_NOTHING"

# Example 2: Model-Based Agent (Smart Sprinkler)
# A model-based agent keeps track of the world's state over time.
class ModelBasedSprinkler:
    def __init__(self):
        self.days_since_rain = 0
        
    def update_state(self, rained_today):
        if rained_today:
            self.days_since_rain = 0
        else:
            self.days_since_rain += 1
            
    def act(self):
        # Acts based on the internal state (history) rather than just current percept
        if self.days_since_rain >= 3:
            return "WATER_PLANTS"
        else:
            return "WAIT"

if __name__ == "__main__":
    print("--- Simple Reflex Agent ---")
    thermostat = SimpleReflexThermostat(desired_temp=22)
    print(f"Current temp 18 -> Action: {thermostat.act(18)}")
    print(f"Current temp 25 -> Action: {thermostat.act(25)}")
    print(f"Current temp 22 -> Action: {thermostat.act(22)}")

    print("\n--- Model-Based Agent ---")
    sprinkler = ModelBasedSprinkler()
    # Simulate weather over 6 days
    weather_history = [False, False, True, False, False, False]
    for day, rained in enumerate(weather_history):
        sprinkler.update_state(rained)
        action = sprinkler.act()
        print(f"Day {day+1}: Rained={rained} -> Action: {action}")
