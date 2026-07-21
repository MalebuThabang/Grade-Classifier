# grade_classifier.py
# Student Grade Classifier - Generates a report card for a learner

def main():
    # Collect learner information
    print("=" * 50)
    print("STUDENT GRADE CLASSIFIER")
    print("=" * 50)
    
    learner_name = input("Enter learner's name: ")
    
    # Collect marks for three subjects
    print("\nEnter marks for three subjects (0-100):")
    subject1 = float(input("Subject 1 mark: "))
    subject2 = float(input("Subject 2 mark: "))
    subject3 = float(input("Subject 3 mark: "))
    
    # Calculate average
    average = (subject1 + subject2 + subject3) / 3
    
    # Assign letter grade based on average
    if average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"
    
    # Assign Pass/Fail status
    if average >= 50:
        status = "Pass"
    else:
        status = "Fail"
    
    # Check for intervention flags (any subject below 40)
    needs_intervention = False
    intervention_subjects = []
    
    if subject1 < 40:
        needs_intervention = True
        intervention_subjects.append("Subject 1")
    if subject2 < 40:
        needs_intervention = True
        intervention_subjects.append("Subject 2")
    if subject3 < 40:
        needs_intervention = True
        intervention_subjects.append("Subject 3")
    
    # Display formatted report card
    print("\n" + "=" * 50)
    print("REPORT CARD")
    print("=" * 50)
    print(f"Student Name: {learner_name}")
    print("-" * 50)
    print(f"Subject 1 Mark: {subject1:.2f}")
    print(f"Subject 2 Mark: {subject2:.2f}")
    print(f"Subject 3 Mark: {subject3:.2f}")
    print("-" * 50)
    print(f"Average Mark: {average:.2f}")
    print(f"Letter Grade: {grade}")
    print(f"Status: {status}")
    print("-" * 50)
    
    # Display intervention flags if any
    if needs_intervention:
        print("  INTERVENTION REQUIRED")
        print(f"   Subject(s) below 40: {', '.join(intervention_subjects)}")
        print("   Additional support recommended for these subjects")
    else:
        print("✓ No intervention required - all subjects at or above 40")
    
    print("=" * 50)

if __name__ == "__main__":
    main()