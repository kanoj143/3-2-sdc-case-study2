"""
Main application for Fever Diagnosis System
Provides command-line interface for user interaction
"""

import sys
from fuzzy_system import FeverDiagnosisSystem

def display_banner():
    """Display application banner"""
    print("\n" + "="*60)
    print("      FUZZY LOGIC-BASED FEVER DIAGNOSIS SYSTEM")
    print("="*60)
    print("\nThis system evaluates fever severity based on:")
    print("  • Body Temperature (35°C - 41°C)")
    print("  • Headache Intensity (0-10 scale)")
    print("  • Fatigue Level (0-10 scale)")
    print("\n" + "-"*60)

def get_user_input():
    """Get and validate user inputs"""
    
    print("\nPlease enter patient symptoms:")
    
    # Get temperature
    while True:
        try:
            temp = float(input("Body Temperature (°C, 35-41): "))
            if 35 <= temp <= 41:
                break
            print("Error: Temperature must be between 35°C and 41°C")
        except ValueError:
            print("Error: Please enter a valid number")
    
    # Get headache intensity
    while True:
        try:
            headache = float(input("Headache Intensity (0-10, 0=None, 10=Severe): "))
            if 0 <= headache <= 10:
                break
            print("Error: Headache intensity must be between 0 and 10")
        except ValueError:
            print("Error: Please enter a valid number")
    
    # Get fatigue level
    while True:
        try:
            fatigue = float(input("Fatigue Level (0-10, 0=None, 10=Severe): "))
            if 0 <= fatigue <= 10:
                break
            print("Error: Fatigue level must be between 0 and 10")
        except ValueError:
            print("Error: Please enter a valid number")
    
    return temp, headache, fatigue

def display_results(severity_score, severity_category, details):
    """Display diagnosis results"""
    
    print("\n" + "="*60)
    print("               DIAGNOSIS RESULTS")
    print("="*60)
    
    print(f"\nSeverity Score: {severity_score:.2f}/100")
    print(f"Severity Category: {severity_category}")
    
    print("\n" + "-"*60)
    print("Detailed Analysis:")
    print("-"*60)
    
    # Display fuzzified inputs
    print("\nFuzzified Inputs:")
    for var_name, memberships in details['fuzzified_inputs'].items():
        print(f"  {var_name.capitalize()}:")
        for set_name, degree in memberships.items():
            if degree > 0:
                print(f"    - {set_name}: {degree:.3f}")
    
    # Display rule strengths
    print("\nRule Activation Strengths:")
    for set_name, strength in details['rule_strengths'].items():
        if strength > 0:
            print(f"  - {set_name} fever: {strength:.3f}")
    
    # Display interpretation
    print("\n" + "-"*60)
    print("Interpretation:")
    print("-"*60)
    
    if severity_category == "Normal":
        print("The patient appears to have normal body condition.")
        print("Recommendation: No specific treatment needed.")
    elif severity_category == "Mild":
        print("The patient shows mild fever symptoms.")
        print("Recommendation: Rest, hydration, and monitor symptoms.")
    else:  # High
        print("The patient shows high fever symptoms.")
        print("Recommendation: Consult a doctor immediately.")
        print("              Consider fever-reducing medication.")
    
    print("\n" + "="*60)

def display_membership_info(system):
    """Display information about membership functions"""
    print("\n" + "-"*60)
    print("Membership Function Information:")
    print("-"*60)
    
    print("\nTemperature Ranges (°C):")
    print("  Normal: 35.0 - 37.5 (peak at 36.5)")
    print("  Mild:   37.0 - 39.0 (peak at 38.0)")
    print("  High:   38.0 - 41.0 (peak at 40.0)")
    
    print("\nHeadache Intensity (0-10 scale):")
    print("  None:   0.0 - 3.0 (peak at 0)")
    print("  Mild:   1.0 - 7.0 (peak at 4)")
    print("  Severe: 5.0 - 10.0 (peak at 8)")
    
    print("\nFatigue Level (0-10 scale):")
    print("  None:     0.0 - 4.0 (peak at 0)")
    print("  Moderate: 2.0 - 8.0 (peak at 5)")
    print("  Severe:   6.0 - 10.0 (peak at 9)")
    
    print("\nFever Severity (0-100 scale):")
    print("  Normal: 0 - 40")
    print("  Mild:   30 - 70 (peak at 50)")
    print("  High:   60 - 100")

def test_cases(system):
    """Run predefined test cases"""
    print("\n" + "="*60)
    print("Running Test Cases")
    print("="*60)
    
    test_cases = [
        (36.5, 1.0, 2.0, "Normal case"),
        (37.8, 4.0, 5.0, "Mild fever with moderate symptoms"),
        (39.5, 8.0, 9.0, "High fever with severe symptoms"),
        (37.0, 9.0, 9.0, "Borderline temperature with severe symptoms"),
        (36.0, 9.0, 2.0, "Normal temperature with severe headache")
    ]
    
    for temp, headache, fatigue, description in test_cases:
        print(f"\nTest: {description}")
        print(f"Inputs: Temp={temp}°C, Headache={headache}/10, Fatigue={fatigue}/10")
        
        score, category, _ = system.diagnose(temp, headache, fatigue)
        print(f"Result: Score={score:.2f}, Category={category}")
    
    print("\n" + "="*60)

def main():
    """Main application loop"""
    
    # Initialize the fuzzy system
    system = FeverDiagnosisSystem()
    
    while True:
        display_banner()
        
        print("\nMenu:")
        print("  1. Perform Diagnosis")
        print("  2. View Membership Function Info")
        print("  3. Run Test Cases")
        print("  4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == "1":
            # Perform diagnosis
            temp, headache, fatigue = get_user_input()
            score, category, details = system.diagnose(temp, headache, fatigue)
            display_results(score, category, details)
            
        elif choice == "2":
            # Display membership function information
            display_membership_info(system)
            
        elif choice == "3":
            # Run test cases
            test_cases(system)
            
        elif choice == "4":
            print("\nThank you for using the Fever Diagnosis System!")
            print("Exiting...")
            sys.exit(0)
            
        else:
            print("\nInvalid choice. Please enter 1, 2, 3, or 4.")
        
        # Ask to continue
        cont = input("\nPress Enter to continue or 'q' to quit: ").strip().lower()
        if cont == 'q':
            print("\nThank you for using the Fever Diagnosis System!")
            break

if __name__ == "__main__":
    main()