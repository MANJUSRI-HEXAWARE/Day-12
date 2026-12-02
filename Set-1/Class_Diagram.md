# Insurance Policy Hierarchy – Class Diagram

```mermaid
classDiagram
    class PolicyStatus {
        <<enumeration>>
        DRAFT
        ACTIVE
        LAPSED
        CANCELLED
    }
    class Policy {
        <<abstract>>
        -_policy_number: str
        +holder: str
        +status: PolicyStatus
        +policy_number: str
        +calculate_premium()* float
    }
    class MotorPolicy {
        +vehicle_value: float
        +calculate_premium() float
    }
    class HealthPolicy {
        +age: int
        +calculate_premium() float
    }
    class TravelPolicy {
        +travel_days: int
        +calculate_premium() float
    }
    class HomePolicy {
        +property_value: float
        +calculate_premium() float
    }
    Policy --> PolicyStatus
    Policy <|-- MotorPolicy
    Policy <|-- HealthPolicy
    Policy <|-- TravelPolicy
    Policy <|-- HomePolicy
```

`Policy` is the abstract parent class. Each concrete policy implements `calculate_premium()`. `PolicyStatus` stores the policy's status.
