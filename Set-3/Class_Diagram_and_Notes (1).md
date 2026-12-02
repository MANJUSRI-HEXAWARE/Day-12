# Hospital Billing System – Class Diagram and Notes

## Class diagram

```mermaid
classDiagram
    class VisitType {
        <<enumeration>>
        OUTPATIENT
        INPATIENT
        EMERGENCY
    }

    class Patient {
        -__patient_id: str
        +patient_id: str
        +name: str
    }

    class Doctor {
        +doctor_id: str
        +name: str
        +department: str
    }

    class Visit {
        <<abstract>>
        +patient: Patient
        +doctor: Doctor
        +month: str
        +calculate_bill()* float
        +visit_type* VisitType
    }

    class OutPatientVisit {
        +consultation_fee: float
        +test_fee: float
        +calculate_bill() float
    }

    class InPatientVisit {
        +days: int
        +daily_charge: float
        +calculate_bill() float
    }

    class EmergencyVisit {
        +treatment_fee: float
        +surcharge_rate: float
        +calculate_bill() float
    }

    Visit <|-- OutPatientVisit
    Visit <|-- InPatientVisit
    Visit <|-- EmergencyVisit
    Visit *-- Patient
    Visit *-- Doctor
    Visit --> VisitType
```

## Inheritance and composition

**Correct inheritance:** `OutPatientVisit`, `InPatientVisit` and `EmergencyVisit` inherit from `Visit` because each is a type of visit and provides its own `calculate_bill()` method.

**Wrong use of inheritance:** Making `Patient` or `Doctor` inherit from `Visit` would be incorrect. A patient or doctor is not a type of visit.

**Composition alternative:** A `Visit` has a `Patient` and a `Doctor`. The code stores both objects inside each visit, so it models this HAS-A relationship using composition.

## Billing rules used

- Outpatient: consultation fee + test fee.
- Inpatient: number of days × daily charge.
- Emergency: treatment fee + percentage surcharge.

The question does not provide actual fee values or surcharge rates. The program uses sample values for demonstration.

## Run

Use Python 3.10 or later:

```bash
python Hospital_Billing_System.py
```

The bill summary uses one polymorphic loop for all visit types. The department-wise monthly totals are stored and calculated using a nested list.
