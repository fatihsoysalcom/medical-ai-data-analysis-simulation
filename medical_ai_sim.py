import random

# Simulate a simplified patient health profile
def generate_patient_data():
    return {
        "heart_rate": random.randint(60, 100),
        "blood_pressure_systolic": random.randint(110, 140),
        "blood_pressure_diastolic": random.randint(70, 90),
        "temperature": round(random.uniform(36.5, 37.5), 1),
        "cholesterol_ldl": random.randint(80, 150)
    }

# Simulate a basic AI model analyzing patient data for potential anomalies
def analyze_health_data(patient_data):
    recommendations = []

    # Rule-based anomaly detection (simplified AI logic)
    if patient_data["heart_rate"] > 90:
        recommendations.append("High heart rate detected. Consider consulting a doctor.")
    if patient_data["blood_pressure_systolic"] > 130:
        recommendations.append("Elevated systolic blood pressure detected. Monitor closely.")
    if patient_data["temperature"] > 37.2:
        recommendations.append("Slightly elevated temperature. Rest and hydrate.")
    if patient_data["cholesterol_ldl"] > 130:
        recommendations.append("High LDL cholesterol. Dietary adjustments may be beneficial.")

    # If no anomalies, provide a general positive feedback
    if not recommendations:
        recommendations.append("Health metrics appear within normal ranges. Continue healthy habits.")

    return recommendations

# --- Main execution ---
if __name__ == "__main__":
    print("Simulating Medical AI Health Analysis\n")

    # Generate data for a few simulated patients
    for i in range(3):
        patient_id = i + 1
        print(f"--- Analyzing Patient {patient_id} ---")
        patient_data = generate_patient_data()
        print(f"Patient Data: {patient_data}")

        # Use the AI model to analyze the data
        ai_recommendations = analyze_health_data(patient_data)
        print("AI Recommendations:")
        for rec in ai_recommendations:
            print(f"- {rec}")
        print("\n")

    print("Note: This is a simplified simulation. Real medical AI is far more complex and requires extensive validation.")
