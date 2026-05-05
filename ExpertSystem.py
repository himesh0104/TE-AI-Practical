def diagnose(symptoms):
    rules = [
        ({"fever","cough","fatigue"},"Flu","Visit General Physician"),
        ({"fever","rash"},"Allergy or Infection","Visit Dermatologist"),
    ]

    for rule_sym,disease,doctor in rules:
        if rule_sym.issubset(symptoms):
            return disease,doctor
    return "unknow disease","visit General physician"

print("Enter symotons separated by comma: ")
userInput = input().lower()

symptoms = set()
for i in userInput.lower().split(","):
    symptoms.add(i.strip())
disease,doctor = diagnose(symptoms)

print("Disease: ",disease)
print("doctor: ",doctor)