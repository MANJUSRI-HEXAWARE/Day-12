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


```

The bill summary uses one polymorphic loop for all visit types. The department-wise monthly totals are stored and calculated using a nested list.
