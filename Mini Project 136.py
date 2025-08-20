#Gym Membership Management

from datetime import datetime

# ---------------- Member ---------------- #
class Member:
    total_members = 0  # class variable to track total members

    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.subscriptions = []
        self.assigned_trainer = None
        Member.total_members += 1

    def assign_trainer(self, trainer):
        self.assigned_trainer = trainer
        trainer.add_member(self)

    def register_sessions(self, *sessions):
        """Overloading via *args: register for multiple sessions"""
        for session in sessions:
            self.subscriptions.append(session)

    @classmethod
    def get_total_members(cls):
        return cls.total_members

    def __str__(self):
        trainer_name = self.assigned_trainer.name if self.assigned_trainer else "None"
        sessions = ', '.join([s.name for s in self.subscriptions]) if self.subscriptions else "No sessions"
        return f"Member({self.name}, Age: {self.age}, Trainer: {trainer_name}, Sessions: {sessions})"


# ---------------- Trainer ---------------- #
class Trainer:
    def __init__(self, name, specialty):
        self.name = name
        self.specialty = specialty
        self.members = []

    def add_member(self, member):
        self.members.append(member)

    def __str__(self):
        member_names = ', '.join([m.name for m in self.members]) if self.members else "No members"
        return f"Trainer({self.name}, Specialty: {self.specialty}, Members: {member_names})"


# ---------------- Schedule / Session ---------------- #
class Schedule:
    def __init__(self, name, time):
        self.name = name
        self.time = time  # e.g., "10:00 AM"

    def __str__(self):
        return f"{self.name} at {self.time}"


# ---------------- Subscription ---------------- #
class Subscription:
    def __init__(self, member, plan, duration_months):
        self.member = member
        self.plan = plan
        self.duration_months = duration_months
        self.start_date = datetime.now()
        self.end_date = datetime(self.start_date.year, self.start_date.month + duration_months, self.start_date.day)

    def __str__(self):
        return f"Subscription({self.member.name}, Plan: {self.plan}, Duration: {self.duration_months} months)"


# ---------------- Example Usage ---------------- #
if __name__ == "__main__":
    # Trainers
    trainer1 = Trainer("John", "Strength Training")
    trainer2 = Trainer("Emma", "Yoga")

    # Members
    member1 = Member("Alice", 25)
    member2 = Member("Bob", 30)

    # Assign trainers
    member1.assign_trainer(trainer1)
    member2.assign_trainer(trainer2)

    # Sessions
    session1 = Schedule("Morning Yoga", "8:00 AM")
    session2 = Schedule("Cardio Blast", "6:00 PM")
    session3 = Schedule("Weight Lifting", "5:00 PM")

    # Register multiple sessions using *args
    member1.register_sessions(session1, session3)
    member2.register_sessions(session2)

    # Display
    print(member1)
    print(member2)
    print(trainer1)
    print(trainer2)

    # Total members
    print("Total Members:", Member.get_total_members())
