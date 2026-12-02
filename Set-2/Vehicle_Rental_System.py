from abc import ABC, abstractmethod
from enum import Enum


class VehicleType(Enum):
    CAR = "Car"
    BIKE = "Bike"
    VAN = "Van"


class Vehicle(ABC):
    def __init__(self, registration_number: str, mileage: float):
        self.registration_number = registration_number
        self.mileage = mileage

    @property
    def registration_number(self) -> str:
        return self.__registration_number

    @registration_number.setter
    def registration_number(self, value: str) -> None:
        if not value.strip():
            raise ValueError("Registration number cannot be empty.")
        self.__registration_number = value.strip()

    @property
    def mileage(self) -> float:
        return self.__mileage

    @mileage.setter
    def mileage(self, value: float) -> None:
        if value < 0:
            raise ValueError("Mileage cannot be negative.")
        self.__mileage = value

    @abstractmethod
    def daily_rate(self) -> float:
        pass

    @abstractmethod
    def late_fee(self, days: int) -> float:
        pass

    @abstractmethod
    def vehicle_type(self) -> VehicleType:
        pass


class Car(Vehicle):
    def daily_rate(self) -> float:
        return 1500.0

    def late_fee(self, days: int) -> float:
        return max(0, days) * 500.0

    @property
    def vehicle_type(self) -> VehicleType:
        return VehicleType.CAR


class Bike(Vehicle):
    def daily_rate(self) -> float:
        return 500.0

    def late_fee(self, days: int) -> float:
        return max(0, days) * 150.0

    @property
    def vehicle_type(self) -> VehicleType:
        return VehicleType.BIKE


class Van(Vehicle):
    def daily_rate(self) -> float:
        return 2500.0

    def late_fee(self, days: int) -> float:
        return max(0, days) * 800.0

    @property
    def vehicle_type(self) -> VehicleType:
        return VehicleType.VAN


class Customer:
    def __init__(self, name: str, customer_id: str):
        if not name.strip() or not customer_id.strip():
            raise ValueError("Customer name and ID are required.")
        self.name = name
        self.customer_id = customer_id


# Task 3
class Rental:
    def __init__(self, vehicle: Vehicle, customer: Customer, days: int, late_days: int = 0):
        if days <= 0 or late_days < 0:
            raise ValueError("Rental days must be positive and late days cannot be negative.")
        self.vehicle = vehicle
        self.customer = customer
        self.days = days
        self.late_days = late_days

    def calculate_amount(self) -> float:
        return self.vehicle.daily_rate() * self.days + self.vehicle.late_fee(self.late_days)


# Task 5
class RentalService:
    def create_rental(self, vehicle: Vehicle, customer: Customer, days: int, late_days: int = 0) -> Rental:
        return Rental(vehicle, customer, days, late_days)


class BillingService:
    def create_bill(self, rental: Rental) -> str:
        base: float = rental.vehicle.daily_rate() * rental.days
        late: float = rental.vehicle.late_fee(rental.late_days)
        total: float = rental.calculate_amount()
        return (
            f"Customer: {rental.customer.name}\n"
            f"Vehicle: {rental.vehicle.vehicle_type.value}\n"
            f"Registration: {rental.vehicle.registration_number}\n"
            f"Rental charge: Rs. {base:.2f}\n"
            f"Late fee: Rs. {late:.2f}\n"
            f"Total: Rs. {total:.2f}"
        )


class RentalReport:
    def print_revenue(self, rentals: list[Rental]) -> None:
        totals: dict[VehicleType, float] = {kind: 0.0 for kind in VehicleType}
        for rental in rentals:
            totals[rental.vehicle.vehicle_type] += rental.calculate_amount()

        print("\nTOTAL REVENUE BY VEHICLE TYPE")
        for kind in VehicleType:
            print(f"{kind.value:<10} Rs. {totals[kind]:.2f}")
        print(f"{'Overall':<10} Rs. {sum(totals.values()):.2f}")


def main() -> None:
    customer1 = Customer("Anu", "C101")
    customer2 = Customer("Bala", "C102")
    customer3 = Customer("Charan", "C103")

    vehicles: list[Vehicle] = [
        Car("TN01AB1234", 12000),
        Bike("TN02CD5678", 8000),
        Van("TN03EF9012", 22000)
    ]

    rental_service = RentalService()
    billing_service = BillingService()
    rentals: list[Rental] = [
        rental_service.create_rental(vehicles[0], customer1, 3, 1),
        rental_service.create_rental(vehicles[1], customer2, 5, 0),
        rental_service.create_rental(vehicles[2], customer3, 2, 2)
    ]

    # Task 4
    print("VEHICLE RENTAL BILLS")
    print("=" * 35)
    for rental in rentals:
        print(billing_service.create_bill(rental))
        print("-" * 35)

    report = RentalReport()
    report.print_revenue(rentals)


if __name__ == "__main__":
    main()
