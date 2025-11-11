import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path

csv_path = Path(r"C:\Users\smuzz\Python Learning Projects\Healthcare Data Analysis Project\healthcare_dataset.csv")
healthcare_df = pd.read_csv(csv_path)

mcg = healthcare_df[(healthcare_df["Age"] >= 18) & (healthcare_df["Age"] <= 24)]
mcg_1 = mcg[(mcg["Gender"] == "Male")]
mcg_2 = mcg_1[(mcg_1["Medical Condition"] == "Obesity")]
final_mcg = mcg_2[(mcg_2["Admission Type"] == "Emergency")]
del final_mcg["Room Number"] 
del final_mcg["Discharge Date"] 
del final_mcg["Test Results"]
del final_mcg["Name"]
del final_mcg["Insurance Provider"]
del final_mcg["Hospital"]
del final_mcg["Doctor"]
del final_mcg["Date of Admission"]

print(pd.DataFrame(final_mcg))

medication_counts = final_mcg[["Medication"]].value_counts()
print(medication_counts)

bloodtype_counts = final_mcg[["Blood Type"]].value_counts()
print(bloodtype_counts)

medication_counts.plot(kind= 'bar')
plt.xlabel('Medication')
plt.ylabel('Number of Patients')
plt.title('Medication Distribution among Obese Male Patients (18-24) Admitted for Emergency')
plt.show()

bloodtype_counts.plot(kind= 'bar')
plt.xlabel('Blood type')
plt.ylabel('Number of Patients')
plt.title('Blood Type Distribution among Obese Male Patients (18-24) Admitted for Emergency')
plt.show()


# Testing branching with a simple calculator function
def calculator(a, b, op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "/":
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b
    elif op == "*":
        return a * b
    else:
        raise ValueError(f"Unknown operator: {op}")

try:
    x = float(input("Input the 1st number: "))
    y = float(input("Input the 2nd number: "))
    op = input("Operator (+, -, *, /): ").strip()
    result = calculator(x, y, op)
except Exception as e:
    print("Error:", e)
else:
    print("Result:", result)