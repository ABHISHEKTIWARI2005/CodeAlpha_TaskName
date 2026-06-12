# Task 1: Data Redundancy Removal System

class DataRedundancySystem:
    def __init__(self):
        self.database = []

    def validate_data(self, new_item):
        """
        Check if data is valid and not duplicate
        """
        if new_item in self.database:
            return False  # duplicate found
        return True

    def add_data(self, new_item):
        """
        Add only unique data
        """
        if self.validate_data(new_item):
            self.database.append(new_item)
            print(f"Added: {new_item}")
        else:
            print(f"Duplicate found, rejected: {new_item}")

    def show_database(self):
        """
        Display final unique database
        """
        print("\nFinal Database (Unique Records):")
        for item in self.database:
            print("-", item)


# -----------------------------
# Testing the system
# -----------------------------

system = DataRedundancySystem()

new_data = ["Aman", "Rahul", "Priya", "Aman", "Neha", "Rahul", "Simran"]

for item in new_data:
    system.add_data(item)

system.show_database()