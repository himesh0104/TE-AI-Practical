def diagnose(symptoms):
    rules = [
        ({"fever", "cough", "fatigue"}, "Flu", "Visit a general physician."),
        ({"fever", "cough", "breathing problem"}, "Possible pneumonia", "Visit a pulmonologist."),
        ({"fever", "rash"}, "Allergy or infection", "Visit a dermatologist."),
        ({"headache", "nausea", "sensitivity to light"}, "Migraine", "Visit a neurologist."),
        ({"chest pain", "breathlessness", "sweating"}, "Possible cardiac issue", "Visit a cardiologist immediately."),
        ({"stomach pain", "vomiting"}, "Food poisoning or indigestion", "Visit a gastroenterologist."),
    ]

    for rule_symptoms, disease, doctor in rules:
        if rule_symptoms.issubset(symptoms):
            return disease, doctor

    return "Unknown disease", "Visit a general physician."


if __name__ == "__main__":
    print("Enter symptoms separated by comma:")
    user_input = input().lower()

    symptoms = {symptom.strip() for symptom in user_input.split(",") if symptom.strip()}
    disease, doctor = diagnose(symptoms)

    print("Disease:", disease)
    print("Advice:", doctor)
