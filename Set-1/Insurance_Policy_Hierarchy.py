from abc import ABC, abstractmethod
from enum import Enum


class PolicyStatus(Enum):
    DRAFT = "Draft"
    ACTIVE = "Active"
    LAPSED = "Lapsed"
    CANCELLED = "Cancelled"


class Policy(ABC):
    def __init__(self, policy_number: str, holder: str, status: PolicyStatus):
        self.policy_number = policy_number
        self.holder = holder
        self.status = status

    @property
    def policy_number(self) -> str:
        return self._policy_number

    @policy_number.setter
    def policy_number(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Policy number cannot be empty.")
        self._policy_number = value.strip()

    @abstractmethod
    def calculate_premium(self) -> float:
        pass


class MotorPolicy(Policy):
    def __init__(self, policy_number: str, holder: str, vehicle_value: float,
                 status: PolicyStatus = PolicyStatus.ACTIVE):
        super().__init__(policy_number, holder, status)
        self.vehicle_value = vehicle_value

    def calculate_premium(self) -> float:
        return self.vehicle_value * 0.03


class HealthPolicy(Policy):
    def __init__(self, policy_number: str, holder: str, age: int,
                 status: PolicyStatus = PolicyStatus.ACTIVE):
        super().__init__(policy_number, holder, status)
        self.age = age

    def calculate_premium(self) -> float:
        return 3000 + self.age * 100


class TravelPolicy(Policy):
    def __init__(self, policy_number: str, holder: str, travel_days: int,
                 status: PolicyStatus = PolicyStatus.ACTIVE):
        super().__init__(policy_number, holder, status)
        self.travel_days = travel_days

    def calculate_premium(self) -> float:
        return self.travel_days * 250


# Task 1-3
policies: list[Policy] = [
    MotorPolicy("M101", "Arun", 500000),
    HealthPolicy("H102", "Bala", 35),
    TravelPolicy("T103", "Charan", 12),
    MotorPolicy("M104", "Divya", 750000, PolicyStatus.DRAFT),
    HealthPolicy("H105", "Ezhil", 45),
    TravelPolicy("T106", "Farah", 20, PolicyStatus.LAPSED),
    MotorPolicy("M107", "Gokul", 400000),
    HealthPolicy("H108", "Hari", 28, PolicyStatus.CANCELLED)
]

print("INSURANCE POLICY PREMIUM REPORT")
print("-" * 65)
print(f"{'Policy No.':<12}{'Holder':<12}{'Status':<12}{'Premium (Rs.)':>15}")
print("-" * 65)

for policy in policies:
    print(f"{policy.policy_number:<12}{policy.holder:<12}{policy.status.value:<12}{policy.calculate_premium():>15.2f}")


# Task 4
collections: list[list[float]] = [
    [1200, 1500, 1300],
    [1800, 1700, 1600],
    [900, 1100, 1000]
]

regions: list[str] = ["North", "South", "West"]
months: list[str] = ["January", "February", "March"]

print("\nMONTHLY PREMIUM COLLECTION")
print("-" * 55)
print(f"{'Region':<12}{months[0]:>12}{months[1]:>12}{months[2]:>12}{'Total':>12}")

column_totals: list[float] = [0.0, 0.0, 0.0]

for index, row in enumerate(collections):
    row_total: float = sum(row)
    print(f"{regions[index]:<12}{row[0]:>12.2f}{row[1]:>12.2f}{row[2]:>12.2f}{row_total:>12.2f}")
    for column in range(len(row)):
        column_totals[column] += row[column]

print(f"{'Total':<12}{column_totals[0]:>12.2f}{column_totals[1]:>12.2f}{column_totals[2]:>12.2f}{sum(column_totals):>12.2f}")


# Task 5
class HomePolicy(Policy):
    def __init__(self, policy_number: str, holder: str, property_value: float,
                 status: PolicyStatus = PolicyStatus.ACTIVE):
        super().__init__(policy_number, holder, status)
        self.property_value = property_value

    def calculate_premium(self) -> float:
        return self.property_value * 0.005


home_policy: Policy = HomePolicy("HM109", "Isha", 600000)
print("\nOPEN/CLOSED PRINCIPLE DEMONSTRATION")
print(f"{home_policy.policy_number} - {home_policy.holder} - {home_policy.status.value} - Rs. {home_policy.calculate_premium():.2f}")
