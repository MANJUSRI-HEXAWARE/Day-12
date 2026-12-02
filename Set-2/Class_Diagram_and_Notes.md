# Vehicle Rental System – Class Diagram and Notes

## Class diagram

```mermaid
classDiagram
    class VehicleType {
        <<enumeration>>
        CAR
        BIKE
        VAN
    }

    class Vehicle {
        <<abstract>>
        -__registration_number: str
        -__mileage: float
        +registration_number: str
        +mileage: float
        +daily_rate()* float
        +late_fee(days)* float
        +vehicle_type()* VehicleType
    }

    class Car {
        +daily_rate() float
        +late_fee(days) float
    }
    class Bike {
        +daily_rate() float
        +late_fee(days) float
    }
    class Van {
        +daily_rate() float
        +late_fee(days) float
    }
    class Customer {
        +name: str
        +customer_id: str
    }
    class Rental {
        +vehicle: Vehicle
        +customer: Customer
        +days: int
        +late_days: int
        +calculate_amount() float
    }
    class RentalService {
        +create_rental() Rental
    }
    class BillingService {
        +create_bill(rental) str
    }
    class RentalReport {
        +print_revenue(rentals) None
    }

    Vehicle <|-- Car
    Vehicle <|-- Bike
    Vehicle <|-- Van
    Vehicle --> VehicleType
    Rental o-- Vehicle
    Rental o-- Customer
    RentalService ..> Rental
    BillingService ..> Rental
    RentalReport ..> Rental
```

## Composition versus inheritance

- **Inheritance:** `Car`, `Bike` and `Van` inherit from the abstract `Vehicle` class because they are types of vehicles. Each supplies its own daily rate and late-fee rule.
- **Composition (HAS-A):** `Rental` contains a `Vehicle` and a `Customer`. A rental uses these objects; it is not a type of vehicle or customer.

## God-class refactoring and principle

The rental, billing and reporting responsibilities are separated into `RentalService`, `BillingService` and `RentalReport`. This follows the **Single Responsibility Principle (SRP)**: each class has one main responsibility, making the code easier to maintain and test.

## Sample rate assumptions

| Vehicle | Daily rate | Late fee per day |
|---|---:|---:|
| Car | Rs. 1,500 | Rs. 500 |
| Bike | Rs. 500 | Rs. 150 |
| Van | Rs. 2,500 | Rs. 800 |

The question does not specify exact rates, so these are sample values used for demonstration. Rental total = daily rate × rental days + late fee × late days.

## Run

Use Python 3.10 or later:

```bash
python Vehicle_Rental_System.py
```
