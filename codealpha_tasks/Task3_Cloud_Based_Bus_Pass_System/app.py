import threading
import time

class CloudBusPassSystem:
    def __init__(self):
        self.total_seats = 5
        self.lock = threading.Lock()
        self.booked_users = []
        self.price_per_ticket = 100

    # prevent duplicate booking + theft simulation
    def is_valid_user(self, user):
        return user not in self.booked_users

    # booking system (thread-safe = high traffic simulation)
    def book_ticket(self, user):
        with self.lock:
            print(f"\nProcessing request for {user}...")

            # duplicate check
            if not self.is_valid_user(user):
                print(f"❌ Booking failed: {user} already booked (prevents duplicate/theft)")
                return

            # seat availability check
            if self.total_seats <= 0:
                print(f"❌ No seats available for {user}")
                return

            # simulate processing delay (cloud behavior)
            time.sleep(0.5)

            # booking confirmed
            self.booked_users.append(user)
            self.total_seats -= 1

            print(f"✅ Ticket booked for {user}")
            print(f"💰 Price charged: Rs {self.price_per_ticket}")
            print(f"🪑 Seats remaining: {self.total_seats}")

    # system status (scalability check)
    def system_status(self):
        print("\n===== SYSTEM STATUS =====")
        print("Booked Users:", self.booked_users)
        print("Remaining Seats:", self.total_seats)
        print("System Status: Stable & Scalable Simulation ✔")


# ---------------- SIMULATION ----------------

system = CloudBusPassSystem()

# high traffic simulation users
users = ["Aman", "Rahul", "Priya", "Aman", "Neha", "Simran"]

threads = []

for user in users:
    t = threading.Thread(target=system.book_ticket, args=(user,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

system.system_status()