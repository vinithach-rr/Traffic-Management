import os

def run_dynamic_lights():
    os.system('python "Dynamic Lights.py"')

def run_route_optimization():
    os.system('python "route optimisation.py"')

def run_speed_limits():
    os.system('python "Speed Limitations.py"')

def run_traffic_alerts():
    os.system('python "Traffic Alerts.py"')

def display_menu():
    print("\nUrban Traffic Management System")
    print("1. Simulated Dynamic Traffic Light Control")
    print("2. AI-Free Route Optimization Using Rule-Based Logic")
    print("3. Adjusting Speed Limits Based on Traffic")
    print("4. Analyzing Usual Traffic Patterns")
    print("5. Exit")

if __name__ == "__main__":
    while True:
        display_menu()
        choice = input("Select an option (1-5): ")

        if choice == "1":
            print("Running: Simulated Dynamic Traffic Light Control")
            run_dynamic_lights()
        elif choice == "2":
            print("Running: AI-Free Route Optimization Using Rule-Based Logic")
            run_route_optimization()
        elif choice == "3":
            print("Running: Adjusting Speed Limits Based on Traffic")
            run_speed_limits()
        elif choice == "4":
            print("Running: Analyzing Usual Traffic Patterns")
            run_traffic_alerts()
        elif choice == "5":
            print("Exiting. Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")
