from abc import ABC, abstractmethod
from enum import Enum


class VisitType(Enum):
    OUTPATIENT = "Outpatient"
    INPATIENT = "Inpatient"
    EMERGENCY = "Emergency"


class Patient:
    def __init__(self, patient_id: str, name: str):
        if not patient_id.strip() or not name.strip():
            raise ValueError("Patient ID and name are required.")
        self.__patient_id = patient_id.strip()
        self.name = name.strip()

    @property
    def patient_id(self) -> str:
        return self.__patient_id


class Doctor:
    def __init__(self, doctor_id: str, name: str, department: str):
        if not doctor_id.strip() or not name.strip() or not department.strip():
            raise ValueError("Doctor details are required.")
        self.doctor_id = doctor_id.strip()
        self.name = name.strip()
        self.department = department.strip()


class Visit(ABC):
    def __init__(self, patient: Patient, doctor: Doctor, month: str):
        self.patient = patient
        self.doctor = doctor
        self.month = month

    @abstractmethod
    def calculate_bill(self) -> float:
        pass

    @property
    @abstractmethod
    def visit_type(self) -> VisitType:
        pass


class OutPatientVisit(Visit):
    def __init__(self, patient: Patient, doctor: Doctor, consultation_fee: float, test_fee: float, month: str):
        super().__init__(patient, doctor, month)
        self.consultation_fee = consultation_fee
        self.test_fee = test_fee

    @property
    def visit_type(self) -> VisitType:
        return VisitType.OUTPATIENT

    def calculate_bill(self) -> float:
        return self.consultation_fee + self.test_fee


class InPatientVisit(Visit):
    def __init__(self, patient: Patient, doctor: Doctor, days: int, daily_charge: float, month: str):
        super().__init__(patient, doctor, month)
        if days <= 0:
            raise ValueError("Inpatient days must be greater than zero.")
        self.days = days
        self.daily_charge = daily_charge

    @property
    def visit_type(self) -> VisitType:
        return VisitType.INPATIENT

    def calculate_bill(self) -> float:
        return self.days * self.daily_charge


class EmergencyVisit(Visit):
    def __init__(self, patient: Patient, doctor: Doctor, treatment_fee: float, surcharge_rate: float, month: str):
        super().__init__(patient, doctor, month)
        self.treatment_fee = treatment_fee
        self.surcharge_rate = surcharge_rate

    @property
    def visit_type(self) -> VisitType:
        return VisitType.EMERGENCY

    def calculate_bill(self) -> float:
        return self.treatment_fee + (self.treatment_fee * self.surcharge_rate / 100)


def main() -> None:
    cardiologist = Doctor("D101", "Dr. Ravi", "Cardiology")
    pediatrician = Doctor("D102", "Dr. Meena", "Pediatrics")
    orthopedist = Doctor("D103", "Dr. Kumar", "Orthopedics")

    visits: list[Visit] = [
        OutPatientVisit(Patient("P101", "Anu"), cardiologist, 500, 300, "January"),
        InPatientVisit(Patient("P102", "Bala"), pediatrician, 3, 2000, "January"),
        EmergencyVisit(Patient("P103", "Charan"), orthopedist, 4000, 20, "February"),
        OutPatientVisit(Patient("P104", "Divya"), pediatrician, 600, 250, "February"),
        InPatientVisit(Patient("P105", "Ezhil"), cardiologist, 2, 2500, "March"),
        EmergencyVisit(Patient("P106", "Farah"), orthopedist, 5000, 15, "March")
    ]

    # Task 4
    print("HOSPITAL VISIT BILL SUMMARY")
    print("-" * 78)
    print(f"{'Patient ID':<12}{'Patient':<12}{'Visit Type':<14}{'Department':<16}{'Bill (Rs.)':>12}")
    print("-" * 78)

    for visit in visits:
        print(
            f"{visit.patient.patient_id:<12}"
            f"{visit.patient.name:<12}"
            f"{visit.visit_type.value:<14}"
            f"{visit.doctor.department:<16}"
            f"{visit.calculate_bill():>12.2f}"
        )

    departments: list[str] = ["Cardiology", "Pediatrics", "Orthopedics"]
    months: list[str] = ["January", "February", "March"]
    monthly_totals: list[list[float]] = [
        [0.0, 0.0, 0.0],
        [0.0, 0.0, 0.0],
        [0.0, 0.0, 0.0]
    ]

    for visit in visits:
        row: int = departments.index(visit.doctor.department)
        column: int = months.index(visit.month)
        monthly_totals[row][column] += visit.calculate_bill()

    print("\nDEPARTMENT-WISE MONTHLY TOTALS")
    print("-" * 65)
    print(f"{'Department':<16}{months[0]:>12}{months[1]:>12}{months[2]:>12}{'Total':>12}")

    for index, department in enumerate(departments):
        row_total: float = sum(monthly_totals[index])
        print(
            f"{department:<16}"
            f"{monthly_totals[index][0]:>12.2f}"
            f"{monthly_totals[index][1]:>12.2f}"
            f"{monthly_totals[index][2]:>12.2f}"
            f"{row_total:>12.2f}"
        )

    column_totals: list[float] = [
        sum(monthly_totals[row][column] for row in range(len(departments)))
        for column in range(len(months))
    ]
    print(
        f"{'Total':<16}"
        f"{column_totals[0]:>12.2f}"
        f"{column_totals[1]:>12.2f}"
        f"{column_totals[2]:>12.2f}"
        f"{sum(column_totals):>12.2f}"
    )


if __name__ == "__main__":
    main()
